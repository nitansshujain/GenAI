"""
================================================================================
PYTHON FULLSTACK FOR GENAI APPLICATIONS
================================================================================

Complete fullstack patterns for GenAI applications.
Covers: FastAPI backend, WebSocket streaming, Frontend integration, Deployment.
"""

print("=" * 70)
print("PYTHON FULLSTACK FOR GENAI")
print("=" * 70)

import json
import asyncio
from typing import List, Dict, Any, Optional, AsyncGenerator
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


# =============================================================================
# SECTION 1: FASTAPI BACKEND STRUCTURE
# =============================================================================

BACKEND_STRUCTURE = """
================================================================================
SECTION 1: PROJECT STRUCTURE
================================================================================

genai-app/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app entry
│   ├── config.py            # Settings (pydantic-settings)
│   ├── dependencies.py      # Dependency injection
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── v1/
│   │   │   ├── __init__.py
│   │   │   ├── chat.py      # Chat endpoints
│   │   │   ├── documents.py # Document endpoints
│   │   │   └── health.py    # Health checks
│   │   └── router.py        # API router
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   ├── llm.py           # LLM client
│   │   ├── embeddings.py    # Embedding service
│   │   ├── vectorstore.py   # Vector DB client
│   │   └── rag.py           # RAG pipeline
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── schemas.py       # Pydantic models
│   │   └── database.py      # SQLAlchemy models
│   │
│   └── services/
│       ├── __init__.py
│       ├── chat_service.py
│       └── document_service.py
│
├── tests/
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
"""
print(BACKEND_STRUCTURE)


# =============================================================================
# SECTION 2: PYDANTIC MODELS (Schemas)
# =============================================================================

print("\n" + "=" * 50)
print("SECTION 2: PYDANTIC MODELS")
print("=" * 50)


# Request/Response Models
class MessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


@dataclass
class Message:
    role: MessageRole
    content: str
    timestamp: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict:
        return {
            "role": self.role.value,
            "content": self.content,
            "timestamp": self.timestamp.isoformat()
        }


@dataclass
class ChatRequest:
    """Request model for chat endpoint."""
    message: str
    conversation_id: Optional[str] = None
    stream: bool = False
    temperature: float = 0.7
    max_tokens: int = 1000


@dataclass
class ChatResponse:
    """Response model for chat endpoint."""
    message: str
    conversation_id: str
    tokens_used: int
    model: str
    
    def to_dict(self) -> Dict:
        return {
            "message": self.message,
            "conversation_id": self.conversation_id,
            "tokens_used": self.tokens_used,
            "model": self.model
        }


@dataclass
class DocumentUploadResponse:
    """Response for document upload."""
    document_id: str
    filename: str
    chunks_created: int
    status: str


@dataclass  
class SearchResult:
    """Single search result."""
    content: str
    score: float
    metadata: Dict[str, Any]


print("Models defined: Message, ChatRequest, ChatResponse, SearchResult")


# =============================================================================
# SECTION 3: DEPENDENCY INJECTION
# =============================================================================

print("\n" + "=" * 50)
print("SECTION 3: DEPENDENCY INJECTION")
print("=" * 50)

DEPENDENCY_INJECTION = """
# dependencies.py

from functools import lru_cache
from fastapi import Depends
from app.config import Settings
from app.core.llm import LLMClient
from app.core.vectorstore import VectorStore

@lru_cache()
def get_settings() -> Settings:
    return Settings()

def get_llm_client(settings: Settings = Depends(get_settings)) -> LLMClient:
    return LLMClient(
        api_key=settings.openai_api_key,
        model=settings.default_model
    )

def get_vector_store(settings: Settings = Depends(get_settings)) -> VectorStore:
    return VectorStore(
        collection_name=settings.collection_name,
        url=settings.qdrant_url
    )

# Usage in endpoint:
@app.post("/chat")
async def chat(
    request: ChatRequest,
    llm: LLMClient = Depends(get_llm_client),
    vectorstore: VectorStore = Depends(get_vector_store)
):
    ...
"""
print(DEPENDENCY_INJECTION)


# =============================================================================
# SECTION 4: STREAMING RESPONSES
# =============================================================================

print("\n" + "=" * 50)
print("SECTION 4: STREAMING RESPONSES")
print("=" * 50)


class MockLLMClient:
    """Mock LLM client for demonstration."""
    
    async def stream_completion(self, prompt: str) -> AsyncGenerator[str, None]:
        """Stream response tokens."""
        response = "This is a streaming response from the LLM."
        words = response.split()
        for word in words:
            await asyncio.sleep(0.05)  # Simulate token generation
            yield word + " "


async def stream_chat_response(prompt: str) -> AsyncGenerator[str, None]:
    """
    Stream chat response using Server-Sent Events (SSE).
    
    FastAPI endpoint:
    ```python
    from fastapi.responses import StreamingResponse
    
    @app.post("/chat/stream")
    async def chat_stream(request: ChatRequest):
        async def generate():
            async for chunk in stream_chat_response(request.message):
                yield f"data: {json.dumps({'content': chunk})}\\n\\n"
            yield "data: [DONE]\\n\\n"
        
        return StreamingResponse(
            generate(),
            media_type="text/event-stream"
        )
    ```
    """
    llm = MockLLMClient()
    async for token in llm.stream_completion(prompt):
        yield token


# Demo streaming
async def demo_streaming():
    print("Streaming response: ", end="")
    async for token in stream_chat_response("Hello"):
        print(token, end="", flush=True)
    print()

asyncio.run(demo_streaming())


# =============================================================================
# SECTION 5: WEBSOCKET FOR REAL-TIME CHAT
# =============================================================================

print("\n" + "=" * 50)
print("SECTION 5: WEBSOCKET CHAT")
print("=" * 50)

WEBSOCKET_CODE = """
# websocket_chat.py

from fastapi import WebSocket, WebSocketDisconnect
from typing import Dict, List

class ConnectionManager:
    '''Manage WebSocket connections.'''
    
    def __init__(self):
        self.active_connections: Dict[str, WebSocket] = {}
    
    async def connect(self, websocket: WebSocket, client_id: str):
        await websocket.accept()
        self.active_connections[client_id] = websocket
    
    def disconnect(self, client_id: str):
        if client_id in self.active_connections:
            del self.active_connections[client_id]
    
    async def send_message(self, message: str, client_id: str):
        if client_id in self.active_connections:
            await self.active_connections[client_id].send_text(message)
    
    async def stream_response(self, client_id: str, response_generator):
        '''Stream tokens to client.'''
        websocket = self.active_connections.get(client_id)
        if not websocket:
            return
        
        async for token in response_generator:
            await websocket.send_json({
                "type": "token",
                "content": token
            })
        
        await websocket.send_json({"type": "done"})

manager = ConnectionManager()

@app.websocket("/ws/chat/{client_id}")
async def websocket_chat(websocket: WebSocket, client_id: str):
    await manager.connect(websocket, client_id)
    
    try:
        while True:
            data = await websocket.receive_json()
            message = data.get("message", "")
            
            # Stream response
            async def generate():
                async for token in llm.stream(message):
                    yield token
            
            await manager.stream_response(client_id, generate())
    
    except WebSocketDisconnect:
        manager.disconnect(client_id)
"""
print(WEBSOCKET_CODE)


# =============================================================================
# SECTION 6: FRONTEND INTEGRATION (JavaScript)
# =============================================================================

print("\n" + "=" * 50)
print("SECTION 6: FRONTEND INTEGRATION")
print("=" * 50)

FRONTEND_CODE = """
// React component for streaming chat

const ChatComponent = () => {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [isStreaming, setIsStreaming] = useState(false);

  // SSE Streaming
  const sendMessageSSE = async () => {
    setIsStreaming(true);
    setMessages(prev => [...prev, { role: 'user', content: input }]);
    
    const response = await fetch('/api/chat/stream', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: input, stream: true })
    });

    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let assistantMessage = '';

    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      
      const chunk = decoder.decode(value);
      const lines = chunk.split('\\n');
      
      for (const line of lines) {
        if (line.startsWith('data: ')) {
          const data = line.slice(6);
          if (data === '[DONE]') break;
          
          const { content } = JSON.parse(data);
          assistantMessage += content;
          
          // Update UI with streaming content
          setMessages(prev => {
            const newMessages = [...prev];
            const lastIdx = newMessages.length - 1;
            if (newMessages[lastIdx]?.role === 'assistant') {
              newMessages[lastIdx].content = assistantMessage;
            } else {
              newMessages.push({ role: 'assistant', content: assistantMessage });
            }
            return newMessages;
          });
        }
      }
    }
    
    setIsStreaming(false);
    setInput('');
  };

  // WebSocket Streaming
  const connectWebSocket = () => {
    const ws = new WebSocket(`ws://localhost:8000/ws/chat/${clientId}`);
    
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      
      if (data.type === 'token') {
        setMessages(prev => {
          // Append token to last assistant message
          const newMessages = [...prev];
          const lastMsg = newMessages[newMessages.length - 1];
          if (lastMsg?.role === 'assistant') {
            lastMsg.content += data.content;
          } else {
            newMessages.push({ role: 'assistant', content: data.content });
          }
          return newMessages;
        });
      } else if (data.type === 'done') {
        setIsStreaming(false);
      }
    };
    
    return ws;
  };

  return (
    <div className="chat-container">
      <div className="messages">
        {messages.map((msg, i) => (
          <div key={i} className={`message ${msg.role}`}>
            {msg.content}
          </div>
        ))}
      </div>
      <input
        value={input}
        onChange={(e) => setInput(e.target.value)}
        disabled={isStreaming}
      />
      <button onClick={sendMessageSSE} disabled={isStreaming}>
        Send
      </button>
    </div>
  );
};
"""
print(FRONTEND_CODE)


# =============================================================================
# SECTION 7: FILE UPLOAD & DOCUMENT PROCESSING
# =============================================================================

print("\n" + "=" * 50)
print("SECTION 7: FILE UPLOAD")
print("=" * 50)

FILE_UPLOAD = """
# Document upload endpoint

from fastapi import UploadFile, File, BackgroundTasks

@app.post("/documents/upload")
async def upload_document(
    file: UploadFile = File(...),
    background_tasks: BackgroundTasks,
    doc_service: DocumentService = Depends(get_doc_service)
):
    # Validate file type
    allowed_types = ["application/pdf", "text/plain", "text/markdown"]
    if file.content_type not in allowed_types:
        raise HTTPException(400, "Unsupported file type")
    
    # Read file content
    content = await file.read()
    
    # Create document record
    doc_id = str(uuid.uuid4())
    
    # Process in background
    background_tasks.add_task(
        doc_service.process_document,
        doc_id=doc_id,
        content=content,
        filename=file.filename
    )
    
    return {
        "document_id": doc_id,
        "filename": file.filename,
        "status": "processing"
    }

# Background processing
class DocumentService:
    async def process_document(self, doc_id: str, content: bytes, filename: str):
        # 1. Extract text
        text = self.extract_text(content, filename)
        
        # 2. Chunk
        chunks = self.chunker.split(text)
        
        # 3. Embed
        embeddings = await self.embedder.embed_batch(chunks)
        
        # 4. Store in vector DB
        self.vectorstore.upsert(
            ids=[f"{doc_id}_{i}" for i in range(len(chunks))],
            embeddings=embeddings,
            documents=chunks,
            metadata=[{"doc_id": doc_id, "chunk_idx": i} for i in range(len(chunks))]
        )
        
        # 5. Update status
        await self.update_status(doc_id, "completed", len(chunks))
"""
print(FILE_UPLOAD)


# =============================================================================
# SECTION 8: DOCKER & DEPLOYMENT
# =============================================================================

print("\n" + "=" * 50)
print("SECTION 8: DOCKER DEPLOYMENT")
print("=" * 50)

DOCKER_CONFIG = """
# Dockerfile

FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY app/ ./app/

# Run with uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

---

# docker-compose.yml

version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - QDRANT_URL=http://qdrant:6333
      - REDIS_URL=redis://redis:6379
    depends_on:
      - qdrant
      - redis

  qdrant:
    image: qdrant/qdrant:latest
    ports:
      - "6333:6333"
    volumes:
      - qdrant_data:/qdrant/storage

  redis:
    image: redis:alpine
    ports:
      - "6379:6379"

volumes:
  qdrant_data:

---

# Kubernetes deployment

apiVersion: apps/v1
kind: Deployment
metadata:
  name: genai-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: genai-api
  template:
    metadata:
      labels:
        app: genai-api
    spec:
      containers:
      - name: api
        image: genai-app:latest
        ports:
        - containerPort: 8000
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
            cpu: "500m"
        env:
        - name: OPENAI_API_KEY
          valueFrom:
            secretKeyRef:
              name: api-secrets
              key: openai-key
"""
print(DOCKER_CONFIG)


# =============================================================================
# SECTION 9: TESTING
# =============================================================================

print("\n" + "=" * 50)
print("SECTION 9: TESTING")
print("=" * 50)

TESTING_CODE = """
# test_chat.py

import pytest
from httpx import AsyncClient
from unittest.mock import AsyncMock, patch

@pytest.fixture
def mock_llm():
    with patch('app.core.llm.LLMClient') as mock:
        mock.return_value.complete.return_value = "Test response"
        yield mock

@pytest.mark.asyncio
async def test_chat_endpoint(mock_llm):
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post("/api/v1/chat", json={
            "message": "Hello",
            "conversation_id": "test-123"
        })
    
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert data["conversation_id"] == "test-123"

@pytest.mark.asyncio
async def test_chat_streaming():
    async with AsyncClient(app=app, base_url="http://test") as client:
        async with client.stream("POST", "/api/v1/chat/stream", json={
            "message": "Hello",
            "stream": True
        }) as response:
            chunks = []
            async for line in response.aiter_lines():
                if line.startswith("data: "):
                    chunks.append(line[6:])
            
            assert len(chunks) > 0
            assert chunks[-1] == "[DONE]"

@pytest.fixture
async def test_document_upload():
    async with AsyncClient(app=app, base_url="http://test") as client:
        files = {"file": ("test.txt", b"Test content", "text/plain")}
        response = await client.post("/api/v1/documents/upload", files=files)
    
    assert response.status_code == 200
    data = response.json()
    assert "document_id" in data
"""
print(TESTING_CODE)


# =============================================================================
# SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("✅ PYTHON FULLSTACK FOR GENAI COMPLETE!")
print("=" * 70)
print("""
COVERED:
━━━━━━━━
Backend:
  ✓ Project structure
  ✓ Pydantic models
  ✓ Dependency injection
  ✓ Streaming responses (SSE)
  ✓ WebSocket real-time chat
  ✓ File upload & processing
  
Frontend Integration:
  ✓ SSE streaming client
  ✓ WebSocket client
  ✓ React component patterns
  
Deployment:
  ✓ Dockerfile
  ✓ docker-compose
  ✓ Kubernetes basics
  
Testing:
  ✓ Async testing
  ✓ Mock LLM clients
  ✓ Streaming tests
""")
