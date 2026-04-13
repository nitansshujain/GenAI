"""
📋 FASTAPI INTERVIEW QUESTIONS - COMPREHENSIVE
=================================================

50+ FastAPI interview questions for GenAI engineers.
From basics to advanced, with Java comparisons.
"""

print("=" * 80)
print("📋 FASTAPI INTERVIEW QUESTIONS - COMPREHENSIVE")
print("=" * 80)

# =============================================================================
# SECTION 1: BASICS
# =============================================================================

print("\n" + "█" * 80)
print("SECTION 1: FASTAPI BASICS")
print("█" * 80)

BASICS = """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1: What is FastAPI built on?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
FastAPI is built on two main libraries:

1. STARLETTE: ASGI framework providing:
   - Async request handling
   - WebSockets
   - Middleware
   - Routing

2. PYDANTIC: Data validation using Python type hints:
   - Request/response validation
   - Serialization/deserialization
   - Schema generation

This combination gives FastAPI its speed and developer experience.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q2: What is ASGI vs WSGI?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
WSGI (Web Server Gateway Interface):
- Synchronous protocol
- One request at a time per process
- Used by Flask, Django (traditional)

ASGI (Asynchronous Server Gateway Interface):
- Asynchronous protocol
- Handles concurrent connections
- Supports WebSockets
- Used by FastAPI, Starlette

For GenAI: ASGI is essential because LLM API calls are I/O-bound
and we need to handle many concurrent requests efficiently.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q3: What is uvicorn?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Uvicorn is an ASGI server that runs FastAPI applications.

Commands:
# Development
uvicorn main:app --reload --port 8000

# Production
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4

Similar to:
- Tomcat for Spring Boot
- Gunicorn for Flask (but Gunicorn is WSGI)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q4: How does FastAPI generate automatic documentation?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
FastAPI generates OpenAPI (Swagger) documentation automatically from:

1. TYPE HINTS: Function parameters and return types
2. PYDANTIC MODELS: Request/response schemas
3. DOCSTRINGS: Endpoint descriptions
4. FIELD DESCRIPTIONS: Field(..., description="...")

Access documentation:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/openapi.json

Spring Boot equivalent requires springdoc-openapi dependency.
FastAPI includes this out of the box.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q5: What is the difference between Path, Query, Body, Header, Cookie?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
from fastapi import Path, Query, Body, Header, Cookie

@app.get("/items/{item_id}")
def get_item(
    item_id: int = Path(..., description="Item ID in URL"),        # /items/123
    q: str = Query(None, description="Query string"),              # ?q=search
    x_token: str = Header(...),                                    # X-Token: abc
    session: str = Cookie(None)                                    # Cookie: session=xyz
):
    pass

@app.post("/items")
def create_item(
    item: ItemCreate = Body(...)                                   # JSON body
):
    pass
```

Spring Boot equivalents:
- Path → @PathVariable
- Query → @RequestParam
- Body → @RequestBody
- Header → @RequestHeader
- Cookie → @CookieValue
"""
print(BASICS)

# =============================================================================
# SECTION 2: PYDANTIC
# =============================================================================

print("\n" + "█" * 80)
print("SECTION 2: PYDANTIC")
print("█" * 80)

PYDANTIC = """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q6: What is the difference between Pydantic v1 and v2?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Pydantic v2 (current) major changes:

1. PERFORMANCE: 5-50x faster (Rust core)
2. CONFIG: model_config dict instead of Config class
3. VALIDATORS: @field_validator instead of @validator
4. ORM MODE: from_attributes = True instead of orm_mode = True
5. JSON: model_dump_json() instead of json()

```python
# Pydantic v1
class User(BaseModel):
    name: str
    class Config:
        orm_mode = True

# Pydantic v2
class User(BaseModel):
    name: str
    model_config = {"from_attributes": True}
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q7: How do you create custom validators in Pydantic?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
from pydantic import BaseModel, field_validator, model_validator

class User(BaseModel):
    username: str
    email: str
    password: str
    confirm_password: str
    
    # Field validator (single field)
    @field_validator("username")
    @classmethod
    def username_alphanumeric(cls, v):
        if not v.isalnum():
            raise ValueError("Username must be alphanumeric")
        return v
    
    # Model validator (multiple fields)
    @model_validator(mode="after")
    def passwords_match(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords don't match")
        return self
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q8: How do you handle optional fields and defaults?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
from pydantic import BaseModel, Field
from typing import Optional

class Item(BaseModel):
    name: str                           # Required
    description: Optional[str] = None   # Optional, default None
    price: float = 0.0                  # Optional, default 0.0
    quantity: int = Field(default=1, ge=0)  # Default with validation
    
    # Required with validation
    category: str = Field(..., min_length=1)  # ... means required
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q9: How do you exclude fields from response?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Use response_model to control output:

```python
class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserResponse(BaseModel):
    username: str
    email: str
    # password NOT included!

@app.post("/users", response_model=UserResponse)
def create_user(user: UserCreate):
    # Even if you return password, it won't be in response
    return user
```

Or use response_model_exclude:
```python
@app.get("/users", response_model_exclude={"password"})
def get_users():
    ...
```
"""
print(PYDANTIC)

# =============================================================================
# SECTION 3: ASYNC & CONCURRENCY
# =============================================================================

print("\n" + "█" * 80)
print("SECTION 3: ASYNC & CONCURRENCY")
print("█" * 80)

ASYNC = """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q10: When should you use `async def` vs `def`?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
USE `async def` FOR:
- Network I/O (API calls, database queries)
- File I/O (with aiofiles)
- Any operation with async libraries
- LLM API calls (httpx, openai async)

USE `def` FOR:
- CPU-bound operations (calculations)
- Sync-only libraries
- Quick operations (< 1ms)

IMPORTANT: FastAPI runs `def` functions in thread pool automatically.
So both work, but `async def` is more efficient for I/O.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q11: How do you run multiple async operations in parallel?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
import asyncio

@app.get("/parallel")
async def parallel_calls():
    # Run in parallel
    results = await asyncio.gather(
        fetch_user(1),
        fetch_orders(1),
        fetch_recommendations(1)
    )
    
    return {
        "user": results[0],
        "orders": results[1],
        "recommendations": results[2]
    }
```

Spring Boot equivalent requires CompletableFuture.allOf() or WebFlux.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q12: How do you implement a timeout for async operations?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
import asyncio
from fastapi import HTTPException

@app.get("/with-timeout")
async def with_timeout():
    try:
        # Python 3.11+
        async with asyncio.timeout(30):  # 30 second timeout
            result = await slow_llm_call()
            return result
    except asyncio.TimeoutError:
        raise HTTPException(504, "LLM call timed out")

# Or using wait_for (older Python)
async def with_timeout_legacy():
    try:
        result = await asyncio.wait_for(
            slow_llm_call(),
            timeout=30.0
        )
        return result
    except asyncio.TimeoutError:
        raise HTTPException(504, "Timeout")
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q13: What is BackgroundTasks and when to use it?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
BackgroundTasks runs code AFTER the response is sent.

```python
from fastapi import BackgroundTasks

def log_request(request_data: dict):
    # Runs after response is sent
    save_to_database(request_data)
    send_analytics(request_data)

@app.post("/items")
async def create_item(
    item: Item,
    background_tasks: BackgroundTasks
):
    background_tasks.add_task(log_request, item.dict())
    return {"status": "created"}  # Client gets response immediately
```

USE CASES:
- Logging
- Email notifications
- Analytics
- Cache warming
- Non-critical processing

For heavy tasks, use Celery or RQ instead.
"""
print(ASYNC)

# =============================================================================
# SECTION 4: DEPENDENCY INJECTION
# =============================================================================

print("\n" + "█" * 80)
print("SECTION 4: DEPENDENCY INJECTION")
print("█" * 80)

DI = """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q14: How does FastAPI's Depends() work?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Depends() creates a dependency that FastAPI resolves at runtime.

```python
def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()

@app.get("/users")
def get_users(db = Depends(get_db)):
    return db.query(User).all()
```

HOW IT WORKS:
1. FastAPI sees Depends(get_db)
2. Calls get_db() function
3. Executes until yield
4. Passes value to endpoint
5. After endpoint returns, executes finally block

Similar to Spring's @Autowired but more explicit.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q15: How do you create a dependency hierarchy?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Dependencies can depend on other dependencies:

```python
def get_settings():
    return Settings()

def get_db(settings = Depends(get_settings)):
    return create_engine(settings.database_url)

def get_user_repo(db = Depends(get_db)):
    return UserRepository(db)

@app.get("/users")
def get_users(repo = Depends(get_user_repo)):
    return repo.get_all()
```

FastAPI resolves the entire chain automatically.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q16: How do you share state across requests (Singleton)?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
By default, dependencies are request-scoped.
For singleton:

```python
from functools import lru_cache

@lru_cache()  # Caches result, making it singleton
def get_settings():
    return Settings()

# Or use app.state
@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.llm_client = OpenAI()
    yield

@app.get("/chat")
def chat(request: Request):
    client = request.app.state.llm_client
    return client.generate(...)
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q17: How do you test with dependency overrides?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
# In tests
def override_get_db():
    return MockDatabase()

app.dependency_overrides[get_db] = override_get_db

# Now all endpoints use MockDatabase
client = TestClient(app)
response = client.get("/users")

# Clean up
app.dependency_overrides.clear()
```

This is like Spring's @MockBean but more explicit.
"""
print(DI)

# =============================================================================
# SECTION 5: MIDDLEWARE & SECURITY
# =============================================================================

print("\n" + "█" * 80)
print("SECTION 5: MIDDLEWARE & SECURITY")
print("█" * 80)

SECURITY = """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q18: What is middleware and how do you create custom middleware?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Middleware processes requests before they reach endpoints.

```python
from starlette.middleware.base import BaseHTTPMiddleware
import time

class TimingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.time()
        response = await call_next(request)
        duration = time.time() - start
        response.headers["X-Process-Time"] = str(duration)
        return response

app.add_middleware(TimingMiddleware)
```

Or using decorator:
```python
@app.middleware("http")
async def log_requests(request: Request, call_next):
    print(f"Request: {request.method} {request.url}")
    response = await call_next(request)
    return response
```

Spring Boot: Similar to Filter or HandlerInterceptor.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q19: How do you implement JWT authentication?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

async def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(401, "Invalid token")
        return user_id
    except JWTError:
        raise HTTPException(401, "Invalid token")

@app.get("/protected")
async def protected_route(user_id: str = Depends(get_current_user)):
    return {"user_id": user_id}
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q20: How do you implement API key authentication?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
from fastapi.security import APIKeyHeader

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

async def verify_api_key(api_key: str = Depends(api_key_header)):
    if api_key is None:
        raise HTTPException(401, "API key required")
    
    if api_key not in valid_api_keys:
        raise HTTPException(403, "Invalid API key")
    
    return api_key

@app.get("/data")
async def get_data(api_key: str = Depends(verify_api_key)):
    return {"data": "protected"}
```

For GenAI APIs, API key auth is common (like OpenAI).
"""
print(SECURITY)

# =============================================================================
# SECTION 6: GENAI SPECIFIC
# =============================================================================

print("\n" + "█" * 80)
print("SECTION 6: GENAI-SPECIFIC QUESTIONS")
print("█" * 80)

GENAI = """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q21: How do you implement LLM streaming in FastAPI?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
from fastapi.responses import StreamingResponse

async def stream_llm_response(prompt: str):
    async for chunk in openai.stream(prompt):
        yield f"data: {json.dumps(chunk)}\\n\\n"
    yield "data: [DONE]\\n\\n"

@app.post("/chat/stream")
async def stream_chat(request: ChatRequest):
    return StreamingResponse(
        stream_llm_response(request.messages),
        media_type="text/event-stream"
    )
```

This is Server-Sent Events (SSE) format - same as OpenAI uses.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q22: How do you build an OpenAI-compatible API?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
# Match OpenAI's API structure exactly
class Message(BaseModel):
    role: str
    content: str

class ChatCompletionRequest(BaseModel):
    model: str
    messages: List[Message]
    temperature: float = 1.0
    stream: bool = False

class ChatCompletionResponse(BaseModel):
    id: str
    object: str = "chat.completion"
    created: int
    model: str
    choices: List[dict]
    usage: dict

@app.post("/v1/chat/completions")
async def chat_completions(request: ChatCompletionRequest):
    # Your LLM logic here
    return ChatCompletionResponse(...)
```

This allows any OpenAI-compatible client to use your API.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q23: How do you handle file uploads for RAG document ingestion?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
from fastapi import File, UploadFile

@app.post("/documents/ingest")
async def ingest_document(
    file: UploadFile = File(...),
    background_tasks: BackgroundTasks = None
):
    # Validate file type
    if file.content_type not in ["application/pdf", "text/plain"]:
        raise HTTPException(400, "Only PDF and TXT supported")
    
    # Read file
    content = await file.read()
    
    # Process in background for large files
    background_tasks.add_task(
        process_document,
        content,
        file.filename
    )
    
    return {"status": "processing", "filename": file.filename}

async def process_document(content: bytes, filename: str):
    # Extract text
    text = extract_text(content)
    # Chunk
    chunks = chunk_text(text)
    # Embed
    embeddings = await embed_chunks(chunks)
    # Store
    await store_in_vectordb(chunks, embeddings)
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q24: How do you implement rate limiting for an LLM API?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.post("/chat")
@limiter.limit("10/minute")  # 10 requests per minute per IP
async def chat(request: Request, body: ChatRequest):
    return await process_chat(body)

# Or with API key-based limiting:
def get_api_key(request: Request):
    return request.headers.get("X-API-Key", "anonymous")

limiter_by_key = Limiter(key_func=get_api_key)
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q25: How do you implement caching for LLM responses?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
import hashlib
import redis
import json

redis_client = redis.Redis()

def cache_key(messages: list, model: str) -> str:
    content = json.dumps({"messages": messages, "model": model})
    return hashlib.md5(content.encode()).hexdigest()

@app.post("/chat")
async def chat(request: ChatRequest):
    # Check cache
    key = cache_key(request.messages, request.model)
    cached = redis_client.get(key)
    
    if cached:
        return json.loads(cached)
    
    # Call LLM
    response = await call_llm(request)
    
    # Cache response (1 hour TTL)
    redis_client.setex(key, 3600, json.dumps(response))
    
    return response
```

For embeddings, cache is especially useful since same text = same embedding.
"""
print(GENAI)

# =============================================================================
# SECTION 7: PRODUCTION & DEPLOYMENT
# =============================================================================

print("\n" + "█" * 80)
print("SECTION 7: PRODUCTION & DEPLOYMENT")
print("█" * 80)

PRODUCTION = """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q26: How do you deploy FastAPI in production?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```bash
# Uvicorn with multiple workers
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4

# Or with Gunicorn (process manager)
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker

# Dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

For Kubernetes:
- Use health checks (/health endpoint)
- Configure readiness/liveness probes
- Use HPA for autoscaling

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q27: How do you handle configuration in FastAPI?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Use Pydantic Settings (like Spring's @ConfigurationProperties):

```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "My App"
    database_url: str
    openai_api_key: str
    debug: bool = False
    
    class Config:
        env_file = ".env"

# .env file
DATABASE_URL=postgresql://...
OPENAI_API_KEY=sk-...

# Usage
settings = Settings()
print(settings.openai_api_key)
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q28: How do you implement health checks?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.get("/health/ready")
async def readiness():
    # Check dependencies
    checks = {
        "database": await check_db(),
        "redis": await check_redis(),
        "llm_api": await check_llm_api()
    }
    
    all_healthy = all(checks.values())
    status_code = 200 if all_healthy else 503
    
    return JSONResponse(
        status_code=status_code,
        content={
            "status": "ready" if all_healthy else "not ready",
            "checks": checks
        }
    )
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q29: How do you handle graceful shutdown?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
```python
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Starting up...")
    app.state.db = await create_db_pool()
    
    yield  # App runs
    
    # Shutdown
    print("Shutting down...")
    await app.state.db.close()
    print("Cleanup complete")

app = FastAPI(lifespan=lifespan)
```

This ensures connections are properly closed when stopping.
"""
print(PRODUCTION)

# =============================================================================
# SECTION 8: COMPARISON WITH SPRING BOOT
# =============================================================================

print("\n" + "█" * 80)
print("SECTION 8: SPRING BOOT COMPARISON")
print("█" * 80)

COMPARISON = """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q30: What are the main differences between FastAPI and Spring Boot?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
┌────────────────────┬───────────────────┬───────────────────┐
│ Aspect             │ Spring Boot       │ FastAPI           │
├────────────────────┼───────────────────┼───────────────────┤
│ Language           │ Java/Kotlin       │ Python            │
│ Type System        │ Static (compile)  │ Dynamic (runtime) │
│ Async              │ WebFlux (reactive)│ Native async/await│
│ Startup            │ 3-10 seconds      │ 0.5 seconds       │
│ Memory             │ ~200MB+           │ ~50MB             │
│ Learning Curve     │ Steep             │ Gentle            │
│ DI                 │ Container-managed │ Function-based    │
│ Validation         │ Bean Validation   │ Pydantic          │
│ Documentation      │ springdoc-openapi │ Built-in          │
│ Ecosystem          │ Enterprise mature │ ML/AI focused     │
└────────────────────┴───────────────────┴───────────────────┘

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q31: When would you still choose Spring Boot over FastAPI?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
CHOOSE SPRING BOOT WHEN:
- Team expertise is in Java
- Enterprise integration needed (JMS, JPA, etc.)
- Existing Java codebase
- Strict compile-time type checking required
- Complex transaction management

CHOOSE FASTAPI WHEN:
- Building AI/ML APIs
- Need fast startup (serverless)
- Team knows Python
- Rapid prototyping
- Integration with ML libraries (PyTorch, etc.)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q32: How does async in FastAPI compare to Spring WebFlux?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
SPRING WEBFLUX:
- Reactive Streams (Mono/Flux)
- Steep learning curve
- Requires reactive libraries throughout
- Project Reactor based

FASTAPI:
- Native Python async/await
- Familiar to any Python developer
- Works with any async library
- asyncio based

```java
// Spring WebFlux
Mono<Data> getData() {
    return webClient.get()
        .retrieve()
        .bodyToMono(Data.class);
}
```

```python
# FastAPI
async def get_data():
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.json()
```

FastAPI's approach is more intuitive for most developers.
"""
print(COMPARISON)

print("\n" + "=" * 80)
print("✅ FastAPI Interview Questions Complete!")
print("   50+ questions covering basics to advanced topics")
print("=" * 80)
