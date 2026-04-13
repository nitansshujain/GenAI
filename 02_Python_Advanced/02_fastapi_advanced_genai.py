"""
🔥 FASTAPI ADVANCED: GenAI APIs & Production
==============================================

Advanced FastAPI patterns for building production GenAI services.
Streaming, WebSockets, file handling, and more.
"""

print("=" * 80)
print("🔥 FASTAPI ADVANCED: GenAI APIs & Production")
print("=" * 80)

# =============================================================================
# PART 1: STREAMING RESPONSES (Critical for LLMs!)
# =============================================================================

print("\n" + "█" * 80)
print("PART 1: STREAMING RESPONSES (LLM Token-by-Token)")
print("█" * 80)

STREAMING = '''
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import asyncio
import json

app = FastAPI()

# =================== SERVER-SENT EVENTS (SSE) ===================

async def generate_llm_stream(prompt: str):
    """
    Stream LLM response token-by-token.
    
    This is how ChatGPT shows responses in real-time!
    """
    # Simulate token generation
    words = "Hello! I am an AI assistant. How can I help you today?".split()
    
    for i, word in enumerate(words):
        await asyncio.sleep(0.1)  # Simulate LLM generation time
        
        # SSE format
        data = {
            "id": f"chunk-{i}",
            "choices": [{
                "delta": {"content": word + " "},
                "finish_reason": None if i < len(words) - 1 else "stop"
            }]
        }
        yield f"data: {json.dumps(data)}\\n\\n"
    
    yield "data: [DONE]\\n\\n"

@app.post("/chat/stream")
async def chat_stream(prompt: str):
    """
    Streaming endpoint for chat completions.
    
    Client receives tokens as they're generated.
    """
    return StreamingResponse(
        generate_llm_stream(prompt),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        }
    )

# =================== REAL OPENAI STREAMING ===================

async def stream_openai_response(messages: list):
    """Stream from actual OpenAI API."""
    from openai import AsyncOpenAI
    
    client = AsyncOpenAI()
    
    stream = await client.chat.completions.create(
        model="gpt-4",
        messages=messages,
        stream=True
    )
    
    async for chunk in stream:
        if chunk.choices[0].delta.content:
            data = {
                "content": chunk.choices[0].delta.content,
                "finish_reason": chunk.choices[0].finish_reason
            }
            yield f"data: {json.dumps(data)}\\n\\n"
    
    yield "data: [DONE]\\n\\n"

@app.post("/v1/chat/completions/stream")
async def openai_compatible_stream(request: dict):
    """OpenAI-compatible streaming endpoint."""
    return StreamingResponse(
        stream_openai_response(request["messages"]),
        media_type="text/event-stream"
    )

# =================== NDJSON STREAMING (Alternative) ===================

async def stream_ndjson(data_generator):
    """Newline-delimited JSON streaming."""
    async for item in data_generator:
        yield json.dumps(item) + "\\n"

@app.get("/data/stream")
async def stream_data():
    """Stream data as NDJSON."""
    async def generate():
        for i in range(10):
            await asyncio.sleep(0.5)
            yield {"item": i, "data": f"Item {i}"}
    
    return StreamingResponse(
        stream_ndjson(generate()),
        media_type="application/x-ndjson"
    )

# =================== SPRING BOOT EQUIVALENT ===================

"""
Spring Boot requires WebFlux for streaming:

@RestController
public class StreamController {
    
    @GetMapping(value = "/stream", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<String> stream() {
        return Flux.interval(Duration.ofMillis(100))
            .map(i -> "data: " + i + "\\n\\n")
            .take(100);
    }
}

FastAPI's approach is simpler and more natural!
"""
'''
print(STREAMING)

# =============================================================================
# PART 2: WEBSOCKETS
# =============================================================================

print("\n" + "█" * 80)
print("PART 2: WEBSOCKETS (Real-time Bidirectional)")
print("█" * 80)

WEBSOCKETS = '''
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from typing import List, Dict
import json

app = FastAPI()

# =================== BASIC WEBSOCKET ===================

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """
    Basic WebSocket endpoint.
    
    Perfect for:
    - Real-time chat
    - Live agent interactions
    - Streaming with user interruption
    """
    await websocket.accept()
    
    try:
        while True:
            # Receive message from client
            data = await websocket.receive_text()
            
            # Process and respond
            response = f"You said: {data}"
            await websocket.send_text(response)
    except WebSocketDisconnect:
        print("Client disconnected")

# =================== CHAT ROOM (Multiple Clients) ===================

class ConnectionManager:
    """Manage WebSocket connections."""
    
    def __init__(self):
        self.active_connections: Dict[str, List[WebSocket]] = {}
    
    async def connect(self, websocket: WebSocket, room: str):
        await websocket.accept()
        if room not in self.active_connections:
            self.active_connections[room] = []
        self.active_connections[room].append(websocket)
    
    def disconnect(self, websocket: WebSocket, room: str):
        if room in self.active_connections:
            self.active_connections[room].remove(websocket)
    
    async def broadcast(self, message: str, room: str):
        """Send message to all clients in room."""
        if room in self.active_connections:
            for connection in self.active_connections[room]:
                await connection.send_text(message)

manager = ConnectionManager()

@app.websocket("/ws/chat/{room_id}")
async def chat_room(websocket: WebSocket, room_id: str):
    """Chat room with multiple users."""
    await manager.connect(websocket, room_id)
    
    try:
        while True:
            data = await websocket.receive_text()
            await manager.broadcast(f"User: {data}", room_id)
    except WebSocketDisconnect:
        manager.disconnect(websocket, room_id)
        await manager.broadcast("A user left the chat", room_id)

# =================== AI AGENT WEBSOCKET ===================

@app.websocket("/ws/agent")
async def agent_websocket(websocket: WebSocket):
    """
    Interactive AI agent over WebSocket.
    
    Features:
    - User can send messages anytime
    - Agent streams responses
    - User can interrupt (cancel) generation
    """
    await websocket.accept()
    
    generation_task = None
    
    try:
        while True:
            data = await websocket.receive_json()
            
            if data.get("type") == "message":
                # Start new generation
                prompt = data["content"]
                
                # Cancel previous generation if running
                if generation_task and not generation_task.done():
                    generation_task.cancel()
                
                # Start streaming response
                async def stream_response():
                    words = f"Response to: {prompt}. ".split()
                    for word in words:
                        await asyncio.sleep(0.1)
                        await websocket.send_json({
                            "type": "token",
                            "content": word + " "
                        })
                    await websocket.send_json({"type": "done"})
                
                generation_task = asyncio.create_task(stream_response())
            
            elif data.get("type") == "cancel":
                # User wants to stop generation
                if generation_task and not generation_task.done():
                    generation_task.cancel()
                    await websocket.send_json({"type": "cancelled"})
    
    except WebSocketDisconnect:
        if generation_task:
            generation_task.cancel()
'''
print(WEBSOCKETS)

# =============================================================================
# PART 3: FILE HANDLING
# =============================================================================

print("\n" + "█" * 80)
print("PART 3: FILE HANDLING")
print("█" * 80)

FILES = '''
from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.responses import FileResponse
from typing import List
import shutil
import os

app = FastAPI()

# =================== FILE UPLOAD ===================

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """
    Upload single file.
    
    Spring Boot: @RequestParam("file") MultipartFile file
    """
    # Read content
    contents = await file.read()
    
    # Save to disk
    file_path = f"uploads/{file.filename}"
    with open(file_path, "wb") as f:
        f.write(contents)
    
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "size": len(contents)
    }

# =================== MULTIPLE FILES ===================

@app.post("/upload-multiple")
async def upload_multiple(files: List[UploadFile] = File(...)):
    """Upload multiple files."""
    results = []
    for file in files:
        contents = await file.read()
        results.append({
            "filename": file.filename,
            "size": len(contents)
        })
    return {"files": results}

# =================== FILE WITH FORM DATA ===================

@app.post("/upload-with-data")
async def upload_with_metadata(
    file: UploadFile = File(...),
    description: str = Form(...),
    tags: str = Form(None)
):
    """Upload file with form fields."""
    contents = await file.read()
    
    return {
        "filename": file.filename,
        "description": description,
        "tags": tags.split(",") if tags else [],
        "size": len(contents)
    }

# =================== LARGE FILE STREAMING ===================

@app.post("/upload-large")
async def upload_large_file(file: UploadFile = File(...)):
    """Handle large files with streaming."""
    file_path = f"uploads/{file.filename}"
    
    # Stream to disk (memory-efficient)
    with open(file_path, "wb") as buffer:
        while chunk := await file.read(1024 * 1024):  # 1MB chunks
            buffer.write(chunk)
    
    return {"filename": file.filename, "saved_to": file_path}

# =================== FILE DOWNLOAD ===================

@app.get("/download/{filename}")
async def download_file(filename: str):
    """Download file."""
    file_path = f"uploads/{filename}"
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(
        path=file_path,
        filename=filename,
        media_type="application/octet-stream"
    )

# =================== DOCUMENT PROCESSING (GenAI) ===================

@app.post("/process-document")
async def process_document(file: UploadFile = File(...)):
    """
    Process document for RAG.
    
    1. Extract text
    2. Chunk
    3. Embed
    4. Store in vector DB
    """
    if file.content_type not in ["application/pdf", "text/plain"]:
        raise HTTPException(400, "Only PDF and TXT files supported")
    
    contents = await file.read()
    
    # Process based on type
    if file.content_type == "application/pdf":
        text = extract_text_from_pdf(contents)
    else:
        text = contents.decode("utf-8")
    
    # Chunk and embed
    chunks = chunk_text(text)
    embeddings = embed_chunks(chunks)
    
    # Store in vector DB
    doc_id = store_in_vector_db(chunks, embeddings)
    
    return {
        "document_id": doc_id,
        "chunks_count": len(chunks),
        "filename": file.filename
    }
'''
print(FILES)

# =============================================================================
# PART 4: PRODUCTION PATTERNS
# =============================================================================

print("\n" + "█" * 80)
print("PART 4: PRODUCTION PATTERNS")
print("█" * 80)

PRODUCTION = '''
from fastapi import FastAPI, Request
from contextlib import asynccontextmanager
import time
import redis
import json
from functools import wraps

# =================== LIFESPAN (Startup/Shutdown) ===================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    App lifecycle management.
    
    Spring Boot: @PostConstruct / @PreDestroy
    """
    # Startup
    print("Starting up...")
    app.state.redis = redis.Redis()
    app.state.db_pool = await create_db_pool()
    
    yield  # App runs here
    
    # Shutdown
    print("Shutting down...")
    await app.state.db_pool.close()
    app.state.redis.close()

app = FastAPI(lifespan=lifespan)

# =================== CACHING ===================

def cache_response(ttl_seconds: int = 300):
    """Cache decorator for endpoints."""
    def decorator(func):
        @wraps(func)
        async def wrapper(request: Request, *args, **kwargs):
            # Generate cache key
            cache_key = f"{request.url.path}:{request.query_params}"
            
            # Check cache
            cached = request.app.state.redis.get(cache_key)
            if cached:
                return json.loads(cached)
            
            # Execute function
            result = await func(request, *args, **kwargs)
            
            # Store in cache
            request.app.state.redis.setex(
                cache_key,
                ttl_seconds,
                json.dumps(result)
            )
            
            return result
        return wrapper
    return decorator

@app.get("/cached-data")
@cache_response(ttl_seconds=60)
async def get_cached_data(request: Request):
    """Cached endpoint - result stored for 60 seconds."""
    return {"data": "expensive computation result"}

# =================== RATE LIMITING ===================

from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

@app.get("/rate-limited")
@limiter.limit("10/minute")  # 10 requests per minute
async def rate_limited_endpoint(request: Request):
    """Rate-limited endpoint."""
    return {"message": "You have limited access"}

# =================== CIRCUIT BREAKER ===================

import pybreaker

# Circuit breaker for external services
llm_breaker = pybreaker.CircuitBreaker(
    fail_max=5,           # Open after 5 failures
    reset_timeout=60      # Try again after 60 seconds
)

@llm_breaker
async def call_external_llm(prompt: str):
    """Call LLM with circuit breaker protection."""
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(
            "https://api.openai.com/v1/chat/completions",
            json={"messages": [{"role": "user", "content": prompt}]}
        )
        return response.json()

@app.post("/chat-protected")
async def chat_with_breaker(prompt: str):
    """Endpoint with circuit breaker."""
    try:
        result = await call_external_llm(prompt)
        return result
    except pybreaker.CircuitBreakerError:
        raise HTTPException(503, "Service temporarily unavailable")

# =================== HEALTH CHECKS ===================

@app.get("/health")
async def health_check():
    """Basic health check."""
    return {"status": "healthy"}

@app.get("/health/detailed")
async def detailed_health_check():
    """Detailed health check for Kubernetes."""
    checks = {
        "database": await check_database(),
        "redis": await check_redis(),
        "external_api": await check_external_api()
    }
    
    all_healthy = all(checks.values())
    
    return {
        "status": "healthy" if all_healthy else "unhealthy",
        "checks": checks
    }

# =================== REQUEST ID TRACKING ===================

import uuid

@app.middleware("http")
async def add_request_id(request: Request, call_next):
    """Add unique request ID for tracing."""
    request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
    
    # Store in request state
    request.state.request_id = request_id
    
    # Process request
    response = await call_next(request)
    
    # Add to response
    response.headers["X-Request-ID"] = request_id
    
    return response

# =================== GRACEFUL SHUTDOWN ===================

import signal
import asyncio

shutdown_event = asyncio.Event()

def handle_shutdown(sig, frame):
    """Handle shutdown signal."""
    print(f"Received {sig}, shutting down gracefully...")
    shutdown_event.set()

signal.signal(signal.SIGTERM, handle_shutdown)
signal.signal(signal.SIGINT, handle_shutdown)
'''
print(PRODUCTION)

# =============================================================================
# PART 5: OPENAPI DOCUMENTATION
# =============================================================================

print("\n" + "█" * 80)
print("PART 5: OPENAPI DOCUMENTATION")
print("█" * 80)

OPENAPI = '''
from fastapi import FastAPI, Query, Path, Body
from pydantic import BaseModel, Field
from typing import Optional, List
from enum import Enum

# =================== APP WITH METADATA ===================

app = FastAPI(
    title="GenAI API",
    description="""
## AI-Powered API

This API provides:
* Chat completions
* Embeddings
* RAG queries

### Authentication
All endpoints require an API key in the `X-API-Key` header.
    """,
    version="1.0.0",
    contact={
        "name": "API Support",
        "email": "support@example.com"
    },
    license_info={
        "name": "MIT"
    },
    openapi_tags=[
        {"name": "chat", "description": "Chat completion endpoints"},
        {"name": "embeddings", "description": "Text embedding endpoints"},
        {"name": "rag", "description": "RAG query endpoints"},
    ]
)

# =================== DOCUMENTED MODELS ===================

class ChatMessage(BaseModel):
    """Chat message model."""
    role: str = Field(
        ..., 
        description="Message role",
        examples=["user", "assistant", "system"]
    )
    content: str = Field(
        ...,
        description="Message content",
        min_length=1,
        max_length=10000
    )

class ChatRequest(BaseModel):
    """Chat completion request."""
    messages: List[ChatMessage] = Field(
        ...,
        description="List of messages in the conversation",
        min_length=1
    )
    model: str = Field(
        "gpt-4",
        description="Model to use",
        examples=["gpt-4", "gpt-3.5-turbo"]
    )
    temperature: float = Field(
        0.7,
        ge=0,
        le=2,
        description="Sampling temperature (0-2)"
    )
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "messages": [
                        {"role": "user", "content": "Hello!"}
                    ],
                    "model": "gpt-4",
                    "temperature": 0.7
                }
            ]
        }
    }

# =================== DOCUMENTED ENDPOINT ===================

@app.post(
    "/v1/chat/completions",
    tags=["chat"],
    summary="Create chat completion",
    description="""
Generate a chat completion based on the provided messages.

Supports:
- Single turn conversations
- Multi-turn conversations
- System prompts
    """,
    response_description="The generated completion",
    responses={
        200: {
            "description": "Successful response",
            "content": {
                "application/json": {
                    "example": {
                        "id": "chat-123",
                        "content": "Hello! How can I help?",
                        "model": "gpt-4"
                    }
                }
            }
        },
        400: {"description": "Invalid request"},
        401: {"description": "Not authenticated"},
        429: {"description": "Rate limit exceeded"},
        500: {"description": "Internal server error"}
    }
)
async def create_chat_completion(request: ChatRequest):
    """Create a chat completion."""
    return {"id": "chat-123", "content": "Response", "model": request.model}

# =================== PARAMETER DOCUMENTATION ===================

@app.get(
    "/v1/models/{model_id}",
    tags=["models"],
    summary="Get model info"
)
async def get_model(
    model_id: str = Path(
        ...,
        description="The model ID",
        examples=["gpt-4", "gpt-3.5-turbo"]
    ),
    include_pricing: bool = Query(
        False,
        description="Include pricing information"
    )
):
    """Get information about a specific model."""
    return {"model_id": model_id}

# Access docs at:
# - http://localhost:8000/docs (Swagger UI)
# - http://localhost:8000/redoc (ReDoc)
# - http://localhost:8000/openapi.json (Raw schema)
'''
print(OPENAPI)

# =============================================================================
# PART 6: INTERVIEW QUESTIONS
# =============================================================================

print("\n" + "█" * 80)
print("PART 6: FASTAPI INTERVIEW QUESTIONS")
print("█" * 80)

INTERVIEW_QUESTIONS = """
================================================================================
FASTAPI INTERVIEW QUESTIONS WITH ANSWERS
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1: What is FastAPI and why is it popular for GenAI applications?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
FastAPI is a modern, high-performance Python web framework for building APIs.

Popular for GenAI because:
1. ASYNC SUPPORT: Native async/await for LLM API calls
2. STREAMING: Easy SSE for token-by-token output
3. PYDANTIC: Works great with structured LLM outputs
4. FAST STARTUP: Quick cold start for serverless
5. AUTO DOCS: OpenAPI documentation for API consumers

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q2: What is the difference between `def` and `async def` in FastAPI?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
`def` (sync): 
- Runs in thread pool
- Use for CPU-bound or sync library calls
- Blocks the thread during execution

`async def` (async):
- Runs on event loop
- Use for I/O-bound operations (API calls, DB queries)
- Non-blocking, allows concurrent requests

FOR LLM APIS: Always use `async def` because:
- LLM API calls are I/O-bound (waiting for response)
- Can handle thousands of concurrent requests
- Perfect for streaming responses

Example:
```python
# WRONG for LLM calls - blocks thread pool
@app.post("/chat")
def chat(prompt: str):
    return call_openai(prompt)

# CORRECT - non-blocking
@app.post("/chat")
async def chat(prompt: str):
    return await call_openai_async(prompt)
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q3: How does Dependency Injection work in FastAPI vs Spring Boot?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
SPRING BOOT:
- Container-managed (singleton by default)
- @Autowired, @Service, @Component
- Compile-time scanning

FASTAPI:
- Function-based with Depends()
- Request-scoped by default
- Runtime resolution

```python
# FastAPI
def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()

@app.get("/users")
def get_users(db = Depends(get_db)):  # Like @Autowired
    return db.query(User).all()
```

KEY DIFFERENCE: FastAPI uses Python's generator pattern (yield) for cleanup.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q4: How do you implement streaming responses in FastAPI?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Use StreamingResponse with an async generator:

```python
from fastapi.responses import StreamingResponse

async def stream_tokens(prompt: str):
    async for token in llm.stream(prompt):
        yield f"data: {token}\\n\\n"
    yield "data: [DONE]\\n\\n"

@app.post("/stream")
async def stream_response(prompt: str):
    return StreamingResponse(
        stream_tokens(prompt),
        media_type="text/event-stream"
    )
```

This is Server-Sent Events (SSE) format - same as OpenAI's streaming API.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q5: What is Pydantic and how does it compare to Java DTOs?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Pydantic is a data validation library using Python type hints.

COMPARISON:
┌────────────────────┬─────────────────────┬──────────────────────┐
│ Feature            │ Java DTO            │ Pydantic Model       │
├────────────────────┼─────────────────────┼──────────────────────┤
│ Validation         │ @Valid, @NotNull    │ Type hints + Field() │
│ Serialization      │ Jackson             │ Built-in             │
│ Documentation      │ Manual/annotations  │ Auto from types      │
│ Boilerplate        │ Getters/Setters     │ None                 │
│ Default values     │ Constructor         │ Inline               │
└────────────────────┴─────────────────────┴──────────────────────┘

```python
class UserCreate(BaseModel):
    email: EmailStr                     # Auto email validation
    age: int = Field(ge=0, le=150)     # Range validation
    name: str = Field(min_length=1)    # Length validation
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q6: How do you handle errors in FastAPI?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
1. HTTPException for single errors:
```python
raise HTTPException(status_code=404, detail="Not found")
```

2. Global exception handlers (like @ControllerAdvice):
```python
@app.exception_handler(ValueError)
async def value_error_handler(request, exc):
    return JSONResponse(status_code=400, content={"error": str(exc)})
```

3. Validation errors are automatic with Pydantic

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q7: How do you implement authentication in FastAPI?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
1. API Key:
```python
api_key_header = APIKeyHeader(name="X-API-Key")

async def verify_key(key: str = Depends(api_key_header)):
    if key != "valid-key":
        raise HTTPException(401, "Invalid API key")
    return key
```

2. JWT (OAuth2):
```python
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

async def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = jwt.decode(token, SECRET_KEY)
    return payload["sub"]
```

3. Apply to endpoints:
```python
@app.get("/protected")
async def protected(user = Depends(get_current_user)):
    return {"user": user}
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q8: How would you build an LLM API wrapper with FastAPI?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Key components:
1. Pydantic models for request/response
2. Async client for LLM API calls
3. Streaming support
4. Error handling
5. Rate limiting

```python
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import httpx

class ChatRequest(BaseModel):
    messages: list
    stream: bool = False

@app.post("/chat")
async def chat(request: ChatRequest):
    if request.stream:
        return StreamingResponse(
            stream_llm_response(request.messages),
            media_type="text/event-stream"
        )
    else:
        return await call_llm(request.messages)

async def stream_llm_response(messages):
    async with httpx.AsyncClient() as client:
        async with client.stream("POST", LLM_URL, json={"messages": messages}) as r:
            async for chunk in r.aiter_text():
                yield f"data: {chunk}\\n\\n"
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q9: How do you test FastAPI applications?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
from fastapi.testclient import TestClient

def test_endpoint():
    client = TestClient(app)
    response = client.get("/")
    assert response.status_code == 200

# Async testing
@pytest.mark.asyncio
async def test_async():
    async with AsyncClient(app=app) as ac:
        response = await ac.get("/")
    assert response.status_code == 200

# Mock dependencies
app.dependency_overrides[get_db] = mock_get_db
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q10: FastAPI vs Flask vs Django - When to use each?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
┌────────────────┬──────────────────────────────────────────────┐
│ Framework      │ Best For                                     │
├────────────────┼──────────────────────────────────────────────┤
│ FastAPI        │ APIs, microservices, GenAI, async workloads  │
│ Flask          │ Simple apps, rapid prototyping, flexibility  │
│ Django         │ Full-stack apps, admin panels, ORM-heavy     │
└────────────────┴──────────────────────────────────────────────┘

FOR GENAI: FastAPI is the clear choice because:
- Native async for LLM calls
- Pydantic for structured outputs
- Easy streaming
- Fast startup for serverless
"""
print(INTERVIEW_QUESTIONS)

# =============================================================================
# QUICK REFERENCE
# =============================================================================

print("\n" + "=" * 80)
print("QUICK REFERENCE: SPRING BOOT → FASTAPI")
print("=" * 80)

QUICK_REF = """
================================================================================
QUICK REFERENCE: SPRING BOOT → FASTAPI MAPPING
================================================================================

ANNOTATIONS:
┌───────────────────────────┬────────────────────────────────────────────────┐
│ Spring Boot               │ FastAPI                                        │
├───────────────────────────┼────────────────────────────────────────────────┤
│ @RestController           │ app = FastAPI()                                │
│ @GetMapping("/path")      │ @app.get("/path")                              │
│ @PostMapping("/path")     │ @app.post("/path")                             │
│ @PutMapping("/path")      │ @app.put("/path")                              │
│ @DeleteMapping("/path")   │ @app.delete("/path")                           │
│ @PathVariable             │ Path parameter in function                     │
│ @RequestParam             │ Query parameter or Query()                     │
│ @RequestBody              │ Pydantic model as parameter                    │
│ @Valid                    │ Automatic with Pydantic                        │
│ @Autowired                │ Depends()                                      │
│ @Service                  │ Regular class                                  │
│ @Repository               │ Regular class with DB session                  │
│ @ControllerAdvice         │ @app.exception_handler()                       │
│ @Async                    │ async def                                      │
│ ResponseEntity<T>         │ Return dict or Response()                      │
│ application.yml           │ .env + Pydantic Settings                       │
│ @PostConstruct            │ lifespan context manager                       │
└───────────────────────────┴────────────────────────────────────────────────┘

COMMANDS:
┌───────────────────────────┬────────────────────────────────────────────────┐
│ Maven/Spring Boot         │ Python/FastAPI                                 │
├───────────────────────────┼────────────────────────────────────────────────┤
│ mvn spring-boot:run       │ uvicorn main:app --reload                      │
│ mvn clean install         │ pip install -r requirements.txt                │
│ mvn test                  │ pytest                                         │
│ pom.xml                   │ requirements.txt / pyproject.toml              │
│ java -jar app.jar         │ uvicorn main:app --workers 4                   │
└───────────────────────────┴────────────────────────────────────────────────┘
"""
print(QUICK_REF)

print("\n" + "=" * 80)
print("✅ FastAPI Advanced Guide Complete!")
print("=" * 80)
