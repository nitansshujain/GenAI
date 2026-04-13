"""
🍃→⚡ SPRING BOOT vs FASTAPI: Complete Comparison
==================================================

Side-by-side comparison for Java/Spring Boot developers.
FastAPI is the go-to framework for GenAI APIs.
"""

print("=" * 70)
print("🍃→⚡ SPRING BOOT vs FASTAPI")
print("=" * 70)

# =============================================================================
# 1. PROJECT STRUCTURE
# =============================================================================

STRUCTURE = """
================================================================================
1. PROJECT STRUCTURE
================================================================================

SPRING BOOT:                          FASTAPI:
─────────────────────────             ─────────────────────────
my-app/                               my_app/
├── src/                              ├── app/
│   └── main/                         │   ├── __init__.py
│       ├── java/                     │   ├── main.py
│       │   └── com/example/          │   ├── routers/
│       │       ├── Application.java  │   │   ├── __init__.py
│       │       ├── controller/       │   │   └── users.py
│       │       ├── service/          │   ├── services/
│       │       ├── repository/       │   │   └── user_service.py
│       │       ├── model/            │   ├── models/
│       │       └── config/           │   │   └── user.py
│       └── resources/                │   └── schemas/
│           └── application.yml       │       └── user.py
├── pom.xml                           ├── requirements.txt
└── mvnw                              └── Dockerfile

Key differences:
- No compilation step in Python
- Flat package structure (no src/main/java)
- requirements.txt instead of pom.xml
- __init__.py marks Python packages
"""
print(STRUCTURE)

# =============================================================================
# 2. HELLO WORLD API
# =============================================================================

print("\n" + "=" * 70)
print("2. HELLO WORLD API")
print("=" * 70)

HELLO_WORLD = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│         SPRING BOOT                 │           FASTAPI                   │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ @SpringBootApplication              │ from fastapi import FastAPI         │
│ public class Application {          │                                     │
│     public static void main(        │ app = FastAPI()                     │
│             String[] args) {        │                                     │
│         SpringApplication.run(      │ @app.get("/")                       │
│             Application.class,      │ def hello():                        │
│             args);                  │     return {"message": "Hello"}     │
│     }                               │                                     │
│ }                                   │ # Run: uvicorn main:app --reload    │
│                                     │                                     │
│ @RestController                     │                                     │
│ public class HelloController {      │                                     │
│     @GetMapping("/")                │                                     │
│     public Map<String, String>      │                                     │
│             hello() {               │                                     │
│         return Map.of("message",    │                                     │
│                 "Hello");           │                                     │
│     }                               │                                     │
│ }                                   │                                     │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ Lines: ~20                          │ Lines: 7                            │
│ Files: 2+                           │ Files: 1                            │
│ Startup: ~3-5 seconds               │ Startup: ~0.5 seconds               │
└─────────────────────────────────────┴─────────────────────────────────────┘
"""
print(HELLO_WORLD)

# FastAPI Example
from typing import Dict

# from fastapi import FastAPI
# app = FastAPI()

# @app.get("/")
# def hello() -> Dict[str, str]:
#     return {"message": "Hello, World!"}

print("FastAPI code is ready to run with: uvicorn main:app --reload")

# =============================================================================
# 3. REST ENDPOINTS
# =============================================================================

print("\n" + "=" * 70)
print("3. REST ENDPOINTS")
print("=" * 70)

ENDPOINTS = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│         SPRING BOOT                 │           FASTAPI                   │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ @RestController                     │ from fastapi import FastAPI, Path,  │
│ @RequestMapping("/api/users")       │     Query, Body, HTTPException      │
│ public class UserController {       │ from pydantic import BaseModel      │
│                                     │                                     │
│     // GET with path variable       │ app = FastAPI()                     │
│     @GetMapping("/{id}")            │                                     │
│     public User getUser(            │ # GET with path variable            │
│         @PathVariable Long id) {    │ @app.get("/api/users/{id}")         │
│         return userService.         │ def get_user(id: int):              │
│             findById(id);           │     return user_service.find(id)    │
│     }                               │                                     │
│                                     │ # GET with query params             │
│     // GET with query params        │ @app.get("/api/users")              │
│     @GetMapping                     │ def get_users(                      │
│     public List<User> getUsers(     │     skip: int = 0,                  │
│         @RequestParam int skip,     │     limit: int = 10                 │
│         @RequestParam int limit) {  │ ):                                  │
│         return userService.         │     return user_service.find_all(   │
│             findAll(skip, limit);   │         skip, limit)                │
│     }                               │                                     │
│                                     │ # POST with body                    │
│     // POST with body               │ @app.post("/api/users")             │
│     @PostMapping                    │ def create_user(user: UserCreate):  │
│     public User createUser(         │     return user_service.create(user)│
│         @RequestBody UserDto dto) { │                                     │
│         return userService.         │ # PUT                               │
│             create(dto);            │ @app.put("/api/users/{id}")         │
│     }                               │ def update_user(id: int,            │
│                                     │                 user: UserUpdate):  │
│     // PUT                          │     return user_service.update(     │
│     @PutMapping("/{id}")            │         id, user)                   │
│     public User updateUser(         │                                     │
│         @PathVariable Long id,      │ # DELETE                            │
│         @RequestBody UserDto dto) { │ @app.delete("/api/users/{id}")      │
│         return userService.         │ def delete_user(id: int):           │
│             update(id, dto);        │     user_service.delete(id)         │
│     }                               │     return {"status": "deleted"}    │
│ }                                   │                                     │
└─────────────────────────────────────┴─────────────────────────────────────┘
"""
print(ENDPOINTS)

# =============================================================================
# 4. REQUEST/RESPONSE MODELS (DTO vs Pydantic)
# =============================================================================

print("\n" + "=" * 70)
print("4. DTOs vs PYDANTIC MODELS")
print("=" * 70)

MODELS = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│    SPRING BOOT (DTO/Entity)         │    FASTAPI (Pydantic)               │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ // Entity                           │ # SQLAlchemy Model (like Entity)    │
│ @Entity                             │ class User(Base):                   │
│ @Table(name = "users")              │     __tablename__ = "users"         │
│ public class User {                 │     id = Column(Integer, pk=True)   │
│     @Id @GeneratedValue             │     email = Column(String)          │
│     private Long id;                │     name = Column(String)           │
│     private String email;           │                                     │
│     private String name;            │                                     │
│     // getters, setters...          │                                     │
│ }                                   │                                     │
│                                     │ # Pydantic Schema (like DTO)        │
│ // DTO                              │ from pydantic import BaseModel      │
│ public record UserDto(              │                                     │
│     String email,                   │ class UserBase(BaseModel):          │
│     String name                     │     email: str                      │
│ ) {}                                │     name: str                       │
│                                     │                                     │
│ // Or with Lombok                   │ class UserCreate(UserBase):         │
│ @Data @Builder                      │     password: str                   │
│ public class UserDto {              │                                     │
│     private String email;           │ class UserResponse(UserBase):       │
│     private String name;            │     id: int                         │
│ }                                   │                                     │
│                                     │     class Config:                   │
│                                     │         from_attributes = True      │
└─────────────────────────────────────┴─────────────────────────────────────┘
"""
print(MODELS)

# Pydantic example
from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List
from datetime import datetime

class UserBase(BaseModel):
    """Base user schema."""
    email: str = Field(..., description="User email")
    name: str = Field(..., min_length=1, max_length=100)

class UserCreate(UserBase):
    """Schema for creating user."""
    password: str = Field(..., min_length=8)

class UserResponse(UserBase):
    """Schema for user response."""
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True  # Like @JsonIgnoreProperties

# Validation is automatic!
user_data = {"email": "test@example.com", "name": "Test", "password": "secret123"}
user = UserCreate(**user_data)
print(f"Pydantic model: {user}")
print(f"JSON: {user.model_dump_json()}")

# =============================================================================
# 5. DEPENDENCY INJECTION
# =============================================================================

print("\n" + "=" * 70)
print("5. DEPENDENCY INJECTION")
print("=" * 70)

DEPENDENCY = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│         SPRING BOOT                 │           FASTAPI                   │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ // Service with @Autowired          │ from fastapi import Depends         │
│ @Service                            │                                     │
│ public class UserService {          │ # Dependency function               │
│     @Autowired                      │ def get_db():                       │
│     private UserRepository repo;    │     db = SessionLocal()             │
│                                     │     try:                            │
│     public User findById(Long id) { │         yield db                    │
│         return repo.findById(id);   │     finally:                        │
│     }                               │         db.close()                  │
│ }                                   │                                     │
│                                     │ def get_user_service(               │
│ // Constructor injection            │     db: Session = Depends(get_db)   │
│ @Service                            │ ):                                  │
│ public class UserService {          │     return UserService(db)          │
│     private final UserRepository    │                                     │
│         repo;                       │ # Use in endpoint                   │
│                                     │ @app.get("/users/{id}")             │
│     public UserService(             │ def get_user(                       │
│         UserRepository repo) {      │     id: int,                        │
│         this.repo = repo;           │     service: UserService =          │
│     }                               │         Depends(get_user_service)   │
│ }                                   │ ):                                  │
│                                     │     return service.find(id)         │
└─────────────────────────────────────┴─────────────────────────────────────┘

FastAPI Depends() is similar to @Autowired:
- Automatic injection
- Scoped dependencies (request-scoped like Spring)
- Easy to mock for testing
"""
print(DEPENDENCY)

# =============================================================================
# 6. EXCEPTION HANDLING
# =============================================================================

print("\n" + "=" * 70)
print("6. EXCEPTION HANDLING")
print("=" * 70)

EXCEPTIONS = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│         SPRING BOOT                 │           FASTAPI                   │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ @ControllerAdvice                   │ from fastapi import HTTPException   │
│ public class GlobalExceptionHandler │ from fastapi.responses import       │
│ {                                   │     JSONResponse                    │
│     @ExceptionHandler(              │                                     │
│         NotFoundException.class)    │ # Raise HTTP exception              │
│     public ResponseEntity<Error>    │ @app.get("/users/{id}")             │
│     handleNotFound(                 │ def get_user(id: int):              │
│         NotFoundException ex) {     │     user = service.find(id)         │
│         return ResponseEntity       │     if not user:                    │
│             .status(404)            │         raise HTTPException(        │
│             .body(new Error(        │             status_code=404,        │
│                 ex.getMessage()));  │             detail="User not found" │
│     }                               │         )                           │
│ }                                   │     return user                     │
│                                     │                                     │
│ // Custom exception                 │ # Global exception handler          │
│ @ResponseStatus(NOT_FOUND)          │ @app.exception_handler(ValueError)  │
│ public class NotFoundException      │ def value_error_handler(req, exc):  │
│     extends RuntimeException {      │     return JSONResponse(            │
│ }                                   │         status_code=400,            │
│                                     │         content={"error": str(exc)} │
│                                     │     )                               │
└─────────────────────────────────────┴─────────────────────────────────────┘
"""
print(EXCEPTIONS)

# =============================================================================
# 7. ASYNC SUPPORT
# =============================================================================

print("\n" + "=" * 70)
print("7. ASYNC SUPPORT")
print("=" * 70)

ASYNC = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│         SPRING BOOT                 │           FASTAPI                   │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ // Spring WebFlux (reactive)        │ # Native async support              │
│ @RestController                     │ import asyncio                      │
│ public class AsyncController {      │ import httpx                        │
│                                     │                                     │
│     @GetMapping("/data")            │ @app.get("/data")                   │
│     public Mono<Data> getData() {   │ async def get_data():               │
│         return webClient            │     async with httpx.AsyncClient()  │
│             .get()                  │             as client:              │
│             .uri("/external-api")   │         resp = await client.get(    │
│             .retrieve()             │             "/external-api"         │
│             .bodyToMono(Data.class);│         )                           │
│     }                               │         return resp.json()          │
│                                     │                                     │
│     // CompletableFuture            │ # Parallel calls                    │
│     @Async                          │ async def parallel_calls():         │
│     public CompletableFuture<Data>  │     results = await asyncio.gather( │
│         asyncMethod() {             │         call_api_1(),               │
│         return CompletableFuture    │         call_api_2(),               │
│             .completedFuture(data); │         call_api_3()                │
│     }                               │     )                               │
│ }                                   │     return results                  │
└─────────────────────────────────────┴─────────────────────────────────────┘

KEY INSIGHT for GenAI:
- FastAPI's async is perfect for LLM API calls
- Multiple LLM calls can run in parallel
- Streaming responses work naturally
"""
print(ASYNC)

# =============================================================================
# 8. CONFIGURATION
# =============================================================================

print("\n" + "=" * 70)
print("8. CONFIGURATION")
print("=" * 70)

CONFIG = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│    SPRING BOOT (application.yml)    │    FASTAPI (Pydantic Settings)      │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ # application.yml                   │ # settings.py                       │
│ server:                             │ from pydantic_settings import       │
│   port: 8080                        │     BaseSettings                    │
│                                     │                                     │
│ spring:                             │ class Settings(BaseSettings):       │
│   datasource:                       │     port: int = 8000                │
│     url: jdbc:mysql://...           │     database_url: str               │
│     username: ${DB_USER}            │     openai_api_key: str             │
│     password: ${DB_PASS}            │     debug: bool = False             │
│                                     │                                     │
│ app:                                │     class Config:                   │
│   api-key: ${API_KEY}               │         env_file = ".env"           │
│                                     │                                     │
│ # Access with                       │ # Access with                       │
│ @Value("${app.api-key}")            │ settings = Settings()               │
│ private String apiKey;              │ api_key = settings.openai_api_key   │
│                                     │                                     │
│ # Or with @ConfigurationProperties  │ # Auto-loads from .env file!        │
│ @ConfigurationProperties("app")     │                                     │
│ public record AppConfig(            │                                     │
│     String apiKey                   │                                     │
│ ) {}                                │                                     │
└─────────────────────────────────────┴─────────────────────────────────────┘
"""
print(CONFIG)

# =============================================================================
# 9. COMPLETE FASTAPI EXAMPLE
# =============================================================================

print("\n" + "=" * 70)
print("9. COMPLETE FASTAPI EXAMPLE")
print("=" * 70)

COMPLETE_EXAMPLE = '''
# main.py - Complete FastAPI application

from fastapi import FastAPI, HTTPException, Depends, Query
from pydantic import BaseModel, Field
from typing import List, Optional
import httpx

# =================== MODELS (like DTOs) ===================

class ChatMessage(BaseModel):
    """Chat message schema."""
    role: str = Field(..., description="Message role: user/assistant")
    content: str = Field(..., description="Message content")

class ChatRequest(BaseModel):
    """Chat completion request."""
    messages: List[ChatMessage]
    model: str = "gpt-4"
    temperature: float = Field(0.7, ge=0, le=2)
    max_tokens: int = Field(1000, gt=0)

class ChatResponse(BaseModel):
    """Chat completion response."""
    id: str
    content: str
    model: str
    tokens_used: int

# =================== APP SETUP ===================

app = FastAPI(
    title="AI Chat API",
    description="Like a Spring Boot REST API, but for AI",
    version="1.0.0"
)

# =================== DEPENDENCIES (like @Autowired) ===================

async def get_openai_client():
    """Dependency injection for OpenAI client."""
    async with httpx.AsyncClient() as client:
        yield client

# =================== ENDPOINTS (like @RestController) ===================

@app.get("/")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "ai-chat-api"}

@app.post("/api/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    client: httpx.AsyncClient = Depends(get_openai_client)
):
    """
    Chat completion endpoint.
    
    Like Spring Boot: @PostMapping with @RequestBody
    """
    try:
        # Call OpenAI (simplified)
        # response = await client.post("https://api.openai.com/v1/chat/completions", ...)
        
        return ChatResponse(
            id="chat-123",
            content=f"Response to: {request.messages[-1].content}",
            model=request.model,
            tokens_used=100
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/models")
async def list_models(
    provider: Optional[str] = Query(None, description="Filter by provider")
):
    """
    List available models.
    
    Like Spring Boot: @GetMapping with @RequestParam
    """
    models = ["gpt-4", "gpt-3.5-turbo", "claude-3"]
    return {"models": models}

# =================== RUN ===================
# uvicorn main:app --reload --port 8000
'''
print(COMPLETE_EXAMPLE)

# =============================================================================
# 10. MIGRATION CHEAT SHEET
# =============================================================================

print("\n" + "=" * 70)
print("10. MIGRATION CHEAT SHEET")
print("=" * 70)

CHEAT_SHEET = """
┌─────────────────────────────────────────────────────────────────────────────┐
│                    SPRING BOOT → FASTAPI CHEAT SHEET                        │
├───────────────────────────────┬─────────────────────────────────────────────┤
│ Spring Boot                   │ FastAPI                                     │
├───────────────────────────────┼─────────────────────────────────────────────┤
│ @RestController               │ app = FastAPI()                             │
│ @GetMapping("/path")          │ @app.get("/path")                           │
│ @PostMapping("/path")         │ @app.post("/path")                          │
│ @PathVariable                 │ Path parameter in function                  │
│ @RequestParam                 │ Query parameter or Query()                  │
│ @RequestBody                  │ Pydantic model parameter                    │
│ ResponseEntity<T>             │ Return dict or Pydantic model               │
│ @Autowired                    │ Depends()                                   │
│ @Service, @Component          │ Regular class                               │
│ @ControllerAdvice             │ @app.exception_handler()                    │
│ application.yml               │ .env + Pydantic Settings                    │
│ @Value("${prop}")             │ settings.prop                               │
│ @Async                        │ async def                                   │
│ Mono<T> / Flux<T>             │ async/await                                 │
│ @Valid                        │ Pydantic validation (automatic)             │
│ Swagger/OpenAPI (springdoc)   │ Built-in at /docs                          │
├───────────────────────────────┼─────────────────────────────────────────────┤
│ mvn spring-boot:run           │ uvicorn main:app --reload                   │
│ mvn clean install             │ pip install -r requirements.txt             │
│ pom.xml                       │ requirements.txt / pyproject.toml           │
└───────────────────────────────┴─────────────────────────────────────────────┘

WHY FASTAPI FOR GENAI:
1. Async support perfect for LLM APIs
2. Pydantic for structured outputs
3. Fast startup (important for serverless)
4. Auto-generated OpenAPI docs
5. Easy streaming responses
"""
print(CHEAT_SHEET)

print("\n" + "=" * 70)
print("✅ Spring Boot vs FastAPI Comparison Complete!")
print("=" * 70)
