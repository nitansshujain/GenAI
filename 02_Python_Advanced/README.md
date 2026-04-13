# 🚀 Python Advanced - FastAPI & Production

> Building production APIs for GenAI applications

---

## 📚 Contents

| File | Topics |
|------|--------|
| `01_fastapi_complete_guide.py` | FastAPI basics to advanced |
| `02_fastapi_advanced_genai.py` | Streaming, WebSockets, RAG APIs |
| `03_fastapi_interview_questions.py` | 50+ FastAPI Q&A |
| `spring_vs_fastapi.py` | Spring Boot comparison |
| `testing_pytest.py` | Testing with pytest |
| `kafka_python.py` | Kafka integration |

---

## 🔥 FastAPI Essentials

### Basic API
```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Message(BaseModel):
    role: str
    content: str

@app.post("/chat")
async def chat(message: Message):
    return {"response": f"You said: {message.content}"}
```

### Path & Query Parameters
```python
@app.get("/items/{item_id}")
async def get_item(
    item_id: int,                    # Path parameter
    q: str = None,                   # Query parameter (optional)
    limit: int = Query(10, le=100)   # With validation
):
    return {"item_id": item_id, "q": q}
```

### Dependency Injection
```python
from fastapi import Depends

def get_db():
    db = Database()
    try:
        yield db
    finally:
        db.close()

@app.get("/users")
async def get_users(db = Depends(get_db)):
    return db.query(User).all()
```

### Streaming Response (LLM)
```python
from fastapi.responses import StreamingResponse

async def generate_stream(prompt: str):
    for word in "Hello I am an AI".split():
        yield f"data: {word}\n\n"
        await asyncio.sleep(0.1)

@app.post("/chat/stream")
async def chat_stream(prompt: str):
    return StreamingResponse(
        generate_stream(prompt),
        media_type="text/event-stream"
    )
```

### Background Tasks
```python
from fastapi import BackgroundTasks

def process_document(doc_id: str):
    # Long-running task
    pass

@app.post("/upload")
async def upload(file: UploadFile, background_tasks: BackgroundTasks):
    background_tasks.add_task(process_document, file.filename)
    return {"status": "Processing started"}
```

---

## 🔄 Spring Boot vs FastAPI

| Feature | Spring Boot | FastAPI |
|---------|-------------|---------|
| Language | Java | Python |
| Typing | Static | Dynamic + hints |
| DI | @Autowired | Depends() |
| Validation | @Valid | Pydantic |
| Async | WebFlux | Native async |
| Docs | SpringDoc | Auto (Swagger) |

### Controller → Route
```python
# Spring Boot
@RestController
@RequestMapping("/api")
public class UserController {
    @GetMapping("/users/{id}")
    public User getUser(@PathVariable Long id) {...}
}

# FastAPI
@app.get("/api/users/{id}")
async def get_user(id: int):
    return {"id": id}
```

### DTO → Pydantic
```python
# Spring Boot
public class UserDTO {
    @NotNull private String name;
    @Email private String email;
}

# FastAPI
class UserDTO(BaseModel):
    name: str
    email: EmailStr
```

---

## 🧪 Testing with Pytest

### Basic Test
```python
from fastapi.testclient import TestClient

client = TestClient(app)

def test_chat():
    response = client.post("/chat", json={"role": "user", "content": "Hi"})
    assert response.status_code == 200
    assert "response" in response.json()
```

### Async Test
```python
import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_async_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/")
        assert response.status_code == 200
```

### Mocking
```python
from unittest.mock import patch

def test_with_mock():
    with patch("app.llm_client.generate") as mock:
        mock.return_value = "Mocked response"
        response = client.post("/chat", json={"content": "Hi"})
        assert response.json()["response"] == "Mocked response"
```

---

## ❓ Top Interview Questions

### Q1: How does FastAPI handle async?
**Answer:** FastAPI is built on Starlette (ASGI). Use `async def` for I/O-bound operations (API calls, DB). Use `def` for CPU-bound (releases to thread pool).

### Q2: Pydantic v1 vs v2?
**Answer:** v2 is faster (Rust core), uses `model_validate()` instead of `parse_obj()`, `model_dump()` instead of `dict()`.

### Q3: How to handle rate limiting?
```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

@app.get("/api/chat")
@limiter.limit("10/minute")
async def chat(request: Request):
    pass
```

### Q4: JWT Authentication?
```python
from fastapi.security import HTTPBearer
from jose import jwt

security = HTTPBearer()

async def get_current_user(credentials = Depends(security)):
    token = credentials.credentials
    payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    return payload
```

### Q5: How to handle WebSocket for chat?
```python
@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        response = await generate_response(data)
        await websocket.send_text(response)
```

---

## 🏭 Production Patterns

### Health Check
```python
@app.get("/health")
async def health():
    return {"status": "healthy", "version": "1.0.0"}
```

### Graceful Shutdown
```python
@app.on_event("shutdown")
async def shutdown():
    await close_db_connections()
    await cleanup_resources()
```

### Request ID Tracking
```python
from uuid import uuid4

@app.middleware("http")
async def add_request_id(request: Request, call_next):
    request_id = str(uuid4())
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response
```

---

## ✅ Checklist

- [ ] Build REST APIs with FastAPI
- [ ] Use Pydantic for validation
- [ ] Implement dependency injection
- [ ] Handle streaming responses
- [ ] Write tests with pytest
- [ ] Implement authentication
- [ ] Add rate limiting
- [ ] Set up health checks
