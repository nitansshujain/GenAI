"""
🚀 FASTAPI COMPLETE GUIDE: Basics to Advanced
===============================================

Comprehensive FastAPI guide for Java/Spring Boot developers.
From fundamentals to production-ready GenAI APIs.

Run examples: uvicorn 02_fastapi_complete_guide:app --reload
"""

print("=" * 80)
print("🚀 FASTAPI COMPLETE GUIDE: Basics to Advanced")
print("=" * 80)

# =============================================================================
# PART 1: FUNDAMENTALS
# =============================================================================

print("\n" + "█" * 80)
print("PART 1: FASTAPI FUNDAMENTALS")
print("█" * 80)

# =============================================================================
# 1.1 WHAT IS FASTAPI?
# =============================================================================

WHAT_IS_FASTAPI = """
================================================================================
WHAT IS FASTAPI?
================================================================================

FastAPI is a modern, fast web framework for building APIs with Python.

KEY FEATURES:
1. FAST: One of the fastest Python frameworks (Starlette + Pydantic)
2. ASYNC: Native async/await support
3. TYPE HINTS: Uses Python type hints for validation
4. AUTO-DOCS: Automatic OpenAPI (Swagger) documentation
5. VALIDATION: Automatic request/response validation

COMPARISON WITH SPRING BOOT:
┌────────────────────┬───────────────┬───────────────┐
│ Feature            │ Spring Boot   │ FastAPI       │
├────────────────────┼───────────────┼───────────────┤
│ Language           │ Java          │ Python        │
│ Performance        │ High          │ Very High     │
│ Startup Time       │ 3-10 seconds  │ 0.5 seconds   │
│ Async Support      │ WebFlux       │ Native        │
│ Type Safety        │ Compile-time  │ Runtime       │
│ Learning Curve     │ Steep         │ Gentle        │
│ Lines of Code      │ More          │ Less          │
│ Documentation      │ Springdoc     │ Built-in      │
└────────────────────┴───────────────┴───────────────┘

WHY FASTAPI FOR GENAI:
- Perfect for LLM API calls (async)
- Pydantic works great with structured outputs
- Fast startup for serverless deployment
- Easy streaming responses
"""
print(WHAT_IS_FASTAPI)

# =============================================================================
# 1.2 INSTALLATION & SETUP
# =============================================================================

print("\n" + "=" * 70)
print("1.2 INSTALLATION & SETUP")
print("=" * 70)

SETUP = """
================================================================================
INSTALLATION
================================================================================

# Create virtual environment (like Maven project)
python -m venv venv
source venv/bin/activate  # or venv\\Scripts\\activate on Windows

# Install FastAPI and server
pip install fastapi uvicorn[standard]

# Optional but recommended
pip install pydantic[email]   # Email validation
pip install python-multipart  # File uploads
pip install httpx             # Async HTTP client
pip install sqlalchemy        # Database ORM
pip install alembic           # Database migrations (like Flyway)
pip install pytest            # Testing
pip install pytest-asyncio    # Async testing

# requirements.txt
fastapi==0.109.0
uvicorn[standard]==0.27.0
pydantic==2.5.0
httpx==0.26.0

RUNNING THE SERVER:
# Development (auto-reload)
uvicorn main:app --reload --port 8000

# Production
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4

# Equivalent to: mvn spring-boot:run
"""
print(SETUP)

# =============================================================================
# 1.3 HELLO WORLD
# =============================================================================

print("\n" + "=" * 70)
print("1.3 HELLO WORLD")
print("=" * 70)

HELLO_CODE = '''
# =================== MINIMAL FASTAPI APP ===================

from fastapi import FastAPI

# Create app (like @SpringBootApplication)
app = FastAPI(
    title="My API",
    description="API description",
    version="1.0.0"
)

# Health check endpoint
@app.get("/")
def root():
    """Root endpoint - returns status."""
    return {"status": "healthy", "message": "Welcome to FastAPI!"}

# With async (for I/O operations)
@app.get("/async")
async def root_async():
    """Async endpoint."""
    return {"message": "This is async!"}

# =================== SPRING BOOT EQUIVALENT ===================

"""
@SpringBootApplication
public class Application {
    public static void main(String[] args) {
        SpringApplication.run(Application.class, args);
    }
}

@RestController
public class RootController {
    @GetMapping("/")
    public Map<String, String> root() {
        return Map.of("status", "healthy");
    }
}
"""

# Access docs at:
# - http://localhost:8000/docs (Swagger UI)
# - http://localhost:8000/redoc (ReDoc)
'''
print(HELLO_CODE)

# =============================================================================
# PART 2: REQUEST HANDLING
# =============================================================================

print("\n" + "█" * 80)
print("PART 2: REQUEST HANDLING")
print("█" * 80)

# =============================================================================
# 2.1 PATH PARAMETERS
# =============================================================================

print("\n" + "=" * 70)
print("2.1 PATH PARAMETERS")
print("=" * 70)

PATH_PARAMS = '''
from fastapi import FastAPI, Path, HTTPException

app = FastAPI()

# =================== BASIC PATH PARAMETER ===================

@app.get("/users/{user_id}")
def get_user(user_id: int):
    """
    Get user by ID.
    
    Spring Boot equivalent:
    @GetMapping("/users/{userId}")
    public User getUser(@PathVariable Long userId)
    """
    return {"user_id": user_id}

# =================== WITH VALIDATION ===================

@app.get("/items/{item_id}")
def get_item(
    item_id: int = Path(
        ...,                          # Required (like @PathVariable)
        title="Item ID",
        description="The ID of the item",
        ge=1,                         # >= 1 (greater than or equal)
        le=1000                       # <= 1000
    )
):
    """Get item with validated ID (1-1000)."""
    return {"item_id": item_id}

# =================== MULTIPLE PATH PARAMS ===================

@app.get("/users/{user_id}/items/{item_id}")
def get_user_item(user_id: int, item_id: int):
    """
    Spring Boot: @GetMapping("/users/{userId}/items/{itemId}")
    """
    return {"user_id": user_id, "item_id": item_id}

# =================== ENUM PATH PARAMETER ===================

from enum import Enum

class ModelName(str, Enum):
    GPT4 = "gpt-4"
    GPT35 = "gpt-3.5-turbo"
    CLAUDE = "claude-3"

@app.get("/models/{model_name}")
def get_model(model_name: ModelName):
    """Only accepts valid model names."""
    return {"model": model_name, "value": model_name.value}
'''
print(PATH_PARAMS)

# =============================================================================
# 2.2 QUERY PARAMETERS
# =============================================================================

print("\n" + "=" * 70)
print("2.2 QUERY PARAMETERS")
print("=" * 70)

QUERY_PARAMS = '''
from fastapi import FastAPI, Query
from typing import Optional, List

app = FastAPI()

# =================== BASIC QUERY PARAMS ===================

@app.get("/items")
def list_items(skip: int = 0, limit: int = 10):
    """
    GET /items?skip=0&limit=10
    
    Spring Boot: @RequestParam int skip, @RequestParam int limit
    """
    return {"skip": skip, "limit": limit}

# =================== OPTIONAL PARAMETERS ===================

@app.get("/search")
def search(
    q: Optional[str] = None,
    category: Optional[str] = None
):
    """
    All params optional.
    GET /search?q=python or GET /search?category=books
    """
    results = {"query": q, "category": category}
    return results

# =================== WITH VALIDATION ===================

@app.get("/items/validated")
def list_items_validated(
    q: str = Query(
        ...,                              # Required
        min_length=3,                     # Minimum 3 characters
        max_length=50,                    # Maximum 50 characters
        regex="^[a-zA-Z0-9 ]+$",          # Only alphanumeric
        title="Search Query",
        description="Search query string"
    ),
    skip: int = Query(0, ge=0),           # >= 0
    limit: int = Query(10, ge=1, le=100)  # 1-100
):
    """Query with validation rules."""
    return {"q": q, "skip": skip, "limit": limit}

# =================== LIST QUERY PARAMS ===================

@app.get("/items/filter")
def filter_items(
    tags: List[str] = Query(
        default=[],
        description="Filter by tags"
    )
):
    """
    GET /items/filter?tags=python&tags=fastapi
    
    Spring Boot: @RequestParam List<String> tags
    """
    return {"tags": tags}

# =================== ALIAS (Different URL param name) ===================

@app.get("/items/search")
def search_items(
    q: str = Query(..., alias="search-query")  # URL uses search-query
):
    """
    GET /items/search?search-query=python
    
    Useful when URL param name isn't valid Python identifier.
    """
    return {"query": q}
'''
print(QUERY_PARAMS)

# =============================================================================
# 2.3 REQUEST BODY (Pydantic Models)
# =============================================================================

print("\n" + "=" * 70)
print("2.3 REQUEST BODY (Pydantic Models)")
print("=" * 70)

REQUEST_BODY = '''
from fastapi import FastAPI, Body
from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import Optional, List
from datetime import datetime

app = FastAPI()

# =================== BASIC MODEL (Like Java DTO) ===================

class UserCreate(BaseModel):
    """
    Request body model.
    
    Spring Boot equivalent:
    public record UserDto(String username, String email, String password) {}
    """
    username: str
    email: str
    password: str

@app.post("/users")
def create_user(user: UserCreate):
    """
    POST /users with JSON body.
    
    Spring Boot: @PostMapping with @RequestBody UserDto user
    """
    return {"username": user.username, "email": user.email}

# =================== WITH VALIDATION ===================

class UserCreateValidated(BaseModel):
    """Model with field validation."""
    
    username: str = Field(
        ...,                              # Required
        min_length=3,
        max_length=50,
        description="Username (3-50 chars)"
    )
    email: EmailStr                        # Email validation (needs pydantic[email])
    password: str = Field(..., min_length=8)
    age: Optional[int] = Field(None, ge=0, le=150)
    
    # Custom validator
    @field_validator("username")
    @classmethod
    def username_alphanumeric(cls, v):
        if not v.isalnum():
            raise ValueError("Username must be alphanumeric")
        return v
    
    # Example for docs
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "username": "johndoe",
                    "email": "john@example.com",
                    "password": "secretpass123",
                    "age": 25
                }
            ]
        }
    }

# =================== NESTED MODELS ===================

class Address(BaseModel):
    street: str
    city: str
    country: str
    zip_code: Optional[str] = None

class UserWithAddress(BaseModel):
    username: str
    email: str
    address: Address              # Nested model
    tags: List[str] = []          # List of strings

@app.post("/users/complete")
def create_user_complete(user: UserWithAddress):
    """
    {
        "username": "john",
        "email": "john@example.com",
        "address": {
            "street": "123 Main St",
            "city": "New York",
            "country": "USA"
        },
        "tags": ["premium", "active"]
    }
    """
    return user

# =================== MULTIPLE BODY PARAMS ===================

class Item(BaseModel):
    name: str
    price: float

class Order(BaseModel):
    item: Item
    quantity: int

@app.post("/orders")
def create_order(
    order: Order,
    priority: int = Body(default=1, ge=1, le=5)  # Extra body param
):
    """Multiple body parameters."""
    return {"order": order, "priority": priority}

# =================== RESPONSE MODEL ===================

class UserResponse(BaseModel):
    """Response model (excludes password!)."""
    id: int
    username: str
    email: str
    created_at: datetime
    
    class Config:
        from_attributes = True  # For ORM objects

@app.post("/users", response_model=UserResponse)
def create_user_with_response(user: UserCreate):
    """
    response_model ensures password is NOT in response.
    Like @JsonIgnore in Java.
    """
    return {
        "id": 1,
        "username": user.username,
        "email": user.email,
        "created_at": datetime.now()
    }
'''
print(REQUEST_BODY)

# =============================================================================
# PART 3: DEPENDENCY INJECTION
# =============================================================================

print("\n" + "█" * 80)
print("PART 3: DEPENDENCY INJECTION")
print("█" * 80)

DEPENDENCY_INJECTION = '''
from fastapi import FastAPI, Depends, HTTPException, Header
from typing import Optional

app = FastAPI()

# =================== BASIC DEPENDENCY ===================

def get_db():
    """
    Database session dependency.
    
    Spring Boot equivalent:
    @Autowired private DataSource dataSource;
    """
    db = DatabaseSession()  # Create session
    try:
        yield db            # Provide to endpoint
    finally:
        db.close()          # Cleanup after request

@app.get("/users")
def get_users(db = Depends(get_db)):
    """
    db is injected automatically.
    
    Spring Boot: public List<User> getUsers(DataSource db)
    """
    return db.query_all_users()

# =================== CLASS-BASED DEPENDENCY (Like @Service) ===================

class UserService:
    """
    Service class.
    
    Spring Boot:
    @Service
    public class UserService {
        @Autowired UserRepository repo;
    }
    """
    def __init__(self, db = Depends(get_db)):
        self.db = db
    
    def get_user(self, user_id: int):
        user = self.db.get(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user
    
    def create_user(self, user_data):
        return self.db.create(user_data)

@app.get("/users/{user_id}")
def get_user(user_id: int, service: UserService = Depends()):
    """
    UserService is instantiated with its dependencies.
    """
    return service.get_user(user_id)

# =================== AUTHENTICATION DEPENDENCY ===================

async def get_current_user(
    authorization: Optional[str] = Header(None)
):
    """
    Auth dependency - runs before endpoint.
    
    Spring Boot: @PreAuthorize or SecurityContext
    """
    if not authorization:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    # Validate token
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid token format")
    
    token = authorization[7:]
    # Decode and validate token...
    
    return {"user_id": 1, "username": "john"}

@app.get("/me")
def get_me(current_user = Depends(get_current_user)):
    """Protected endpoint - requires authentication."""
    return current_user

# =================== REUSABLE DEPENDENCY ===================

def pagination(
    skip: int = 0,
    limit: int = 10
):
    """Reusable pagination params."""
    return {"skip": skip, "limit": limit}

@app.get("/items")
def list_items(pagination: dict = Depends(pagination)):
    return {"pagination": pagination}

@app.get("/products")
def list_products(pagination: dict = Depends(pagination)):
    return {"pagination": pagination}

# =================== NESTED DEPENDENCIES ===================

def get_settings():
    return {"api_key": "secret"}

def get_api_client(settings = Depends(get_settings)):
    """Dependency that depends on another dependency."""
    return APIClient(settings["api_key"])

@app.get("/external")
def call_external(client = Depends(get_api_client)):
    """Chain of dependencies resolved automatically."""
    return client.fetch_data()

# =================== SCOPED DEPENDENCIES ===================

# Request-scoped (default): New instance per request
# Singleton: Use global variable or functools.lru_cache

from functools import lru_cache

@lru_cache()  # Singleton!
def get_config():
    """Loaded once, reused for all requests."""
    return load_config_from_file()
'''
print(DEPENDENCY_INJECTION)

# =============================================================================
# PART 4: ASYNC & CONCURRENCY
# =============================================================================

print("\n" + "█" * 80)
print("PART 4: ASYNC & CONCURRENCY")
print("█" * 80)

ASYNC = '''
import asyncio
import httpx
from fastapi import FastAPI
from typing import List

app = FastAPI()

# =================== SYNC VS ASYNC ===================

# SYNC - Blocks the event loop (use for CPU-bound)
@app.get("/sync")
def sync_endpoint():
    """
    Use regular 'def' for:
    - CPU-bound operations
    - Sync libraries that don't support async
    
    FastAPI runs this in a thread pool.
    """
    result = heavy_cpu_computation()
    return {"result": result}

# ASYNC - Non-blocking (use for I/O-bound)
@app.get("/async")
async def async_endpoint():
    """
    Use 'async def' for:
    - Network calls (API requests)
    - Database queries (async drivers)
    - File I/O
    
    This is the key for LLM APIs!
    """
    async with httpx.AsyncClient() as client:
        response = await client.get("https://api.example.com/data")
        return response.json()

# =================== PARALLEL API CALLS ===================

async def call_openai(prompt: str) -> dict:
    """Call OpenAI API."""
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {API_KEY}"},
            json={"model": "gpt-4", "messages": [{"role": "user", "content": prompt}]}
        )
        return response.json()

@app.post("/batch-process")
async def batch_process(prompts: List[str]):
    """
    Process multiple prompts in PARALLEL.
    
    10 prompts → ~1 second (not 10 seconds!)
    
    Spring Boot equivalent requires WebFlux or CompletableFuture.
    """
    tasks = [call_openai(prompt) for prompt in prompts]
    results = await asyncio.gather(*tasks)
    return {"results": results}

# =================== TIMEOUT HANDLING ===================

@app.get("/with-timeout")
async def with_timeout():
    """Handle slow external services."""
    try:
        async with asyncio.timeout(10):  # 10 second timeout
            result = await slow_external_call()
            return {"result": result}
    except asyncio.TimeoutError:
        raise HTTPException(status_code=504, detail="Request timed out")

# =================== CONCURRENT LIMIT ===================

import asyncio

semaphore = asyncio.Semaphore(5)  # Max 5 concurrent calls

async def rate_limited_call(url: str):
    """Limit concurrent requests."""
    async with semaphore:
        async with httpx.AsyncClient() as client:
            return await client.get(url)

@app.post("/fetch-many")
async def fetch_many(urls: List[str]):
    """Fetch many URLs with concurrency limit."""
    tasks = [rate_limited_call(url) for url in urls]
    results = await asyncio.gather(*tasks)
    return {"results": [r.json() for r in results]}

# =================== BACKGROUND TASKS ===================

from fastapi import BackgroundTasks

def send_notification(email: str, message: str):
    """Long-running task that doesn't block response."""
    # Send email, write to log, etc.
    print(f"Sending to {email}: {message}")

@app.post("/register")
async def register(
    email: str,
    background_tasks: BackgroundTasks
):
    """
    Return immediately, process in background.
    
    Spring Boot: @Async method
    """
    # Process registration...
    
    # Schedule background task
    background_tasks.add_task(send_notification, email, "Welcome!")
    
    return {"status": "registered"}

# =================== STREAMING RESPONSES ===================

from fastapi.responses import StreamingResponse

async def generate_stream():
    """Async generator for streaming."""
    for i in range(10):
        await asyncio.sleep(0.5)  # Simulate token generation
        yield f"data: Token {i}\\n\\n"
    yield "data: [DONE]\\n\\n"

@app.get("/stream")
async def stream_response():
    """
    Server-Sent Events (SSE) for real-time streaming.
    
    Perfect for LLM token-by-token output!
    """
    return StreamingResponse(
        generate_stream(),
        media_type="text/event-stream"
    )
'''
print(ASYNC)

# =============================================================================
# PART 5: MIDDLEWARE & SECURITY
# =============================================================================

print("\n" + "█" * 80)
print("PART 5: MIDDLEWARE & SECURITY")
print("█" * 80)

MIDDLEWARE = '''
from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, HTTPBearer, HTTPAuthorizationCredentials
from starlette.middleware.base import BaseHTTPMiddleware
import time
import jwt

app = FastAPI()

# =================== CORS (Cross-Origin Resource Sharing) ===================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://myapp.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =================== CUSTOM MIDDLEWARE (Like Spring Filters) ===================

class LoggingMiddleware(BaseHTTPMiddleware):
    """
    Log all requests.
    
    Spring Boot: @Component extending OncePerRequestFilter
    """
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        
        # Log request
        print(f"Request: {request.method} {request.url.path}")
        
        # Process request
        response = await call_next(request)
        
        # Log response
        duration = time.time() - start_time
        print(f"Response: {response.status_code} in {duration:.3f}s")
        
        # Add header
        response.headers["X-Process-Time"] = str(duration)
        
        return response

app.add_middleware(LoggingMiddleware)

# =================== RATE LIMITING MIDDLEWARE ===================

from collections import defaultdict
from datetime import datetime

class RateLimitMiddleware(BaseHTTPMiddleware):
    """Simple rate limiting."""
    
    def __init__(self, app, calls_per_minute: int = 60):
        super().__init__(app)
        self.calls_per_minute = calls_per_minute
        self.requests = defaultdict(list)
    
    async def dispatch(self, request: Request, call_next):
        client_ip = request.client.host
        now = datetime.now()
        
        # Clean old requests
        self.requests[client_ip] = [
            t for t in self.requests[client_ip]
            if (now - t).seconds < 60
        ]
        
        # Check rate limit
        if len(self.requests[client_ip]) >= self.calls_per_minute:
            raise HTTPException(status_code=429, detail="Rate limit exceeded")
        
        self.requests[client_ip].append(now)
        return await call_next(request)

# =================== JWT AUTHENTICATION ===================

SECRET_KEY = "your-secret-key"
security = HTTPBearer()

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Verify JWT token.
    
    Spring Boot: JwtTokenProvider / Spring Security
    """
    token = credentials.credentials
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

@app.get("/protected")
def protected_route(user = Depends(verify_token)):
    """Protected endpoint requiring valid JWT."""
    return {"user": user}

# =================== API KEY AUTHENTICATION ===================

from fastapi.security import APIKeyHeader

api_key_header = APIKeyHeader(name="X-API-Key")

async def verify_api_key(api_key: str = Depends(api_key_header)):
    """Verify API key."""
    if api_key != "expected-api-key":
        raise HTTPException(status_code=403, detail="Invalid API key")
    return api_key

@app.get("/api/data")
def get_data(api_key: str = Depends(verify_api_key)):
    """Requires X-API-Key header."""
    return {"data": "secret data"}

# =================== OAUTH2 WITH JWT ===================

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

@app.post("/token")
async def login(username: str, password: str):
    """Login and get JWT token."""
    # Validate credentials...
    
    token = jwt.encode(
        {"sub": username, "exp": datetime.utcnow() + timedelta(hours=1)},
        SECRET_KEY,
        algorithm="HS256"
    )
    return {"access_token": token, "token_type": "bearer"}

@app.get("/users/me")
async def get_current_user(token: str = Depends(oauth2_scheme)):
    """Get current user from token."""
    payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    return {"username": payload["sub"]}
'''
print(MIDDLEWARE)

# =============================================================================
# PART 6: ERROR HANDLING
# =============================================================================

print("\n" + "█" * 80)
print("PART 6: ERROR HANDLING")
print("█" * 80)

ERROR_HANDLING = '''
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, ValidationError

app = FastAPI()

# =================== HTTP EXCEPTIONS ===================

@app.get("/items/{item_id}")
def get_item(item_id: int):
    """
    Raise HTTPException for errors.
    
    Spring Boot: throw new ResponseStatusException(...)
    """
    if item_id < 0:
        raise HTTPException(
            status_code=400,
            detail="Item ID must be positive"
        )
    
    item = find_item(item_id)
    if not item:
        raise HTTPException(
            status_code=404,
            detail="Item not found",
            headers={"X-Error": "Item lookup failed"}  # Custom headers
        )
    
    return item

# =================== CUSTOM EXCEPTION CLASSES ===================

class NotFoundError(Exception):
    """Custom not found exception."""
    def __init__(self, resource: str, id: int):
        self.resource = resource
        self.id = id

class ValidationError(Exception):
    """Custom validation exception."""
    def __init__(self, errors: list):
        self.errors = errors

# =================== EXCEPTION HANDLERS (Like @ControllerAdvice) ===================

@app.exception_handler(NotFoundError)
async def not_found_handler(request: Request, exc: NotFoundError):
    """
    Handle NotFoundError globally.
    
    Spring Boot: @ExceptionHandler(NotFoundException.class)
    """
    return JSONResponse(
        status_code=404,
        content={
            "error": "NOT_FOUND",
            "message": f"{exc.resource} with ID {exc.id} not found",
            "path": str(request.url)
        }
    )

@app.exception_handler(ValidationError)
async def validation_handler(request: Request, exc: ValidationError):
    """Handle validation errors."""
    return JSONResponse(
        status_code=422,
        content={
            "error": "VALIDATION_ERROR",
            "details": exc.errors
        }
    )

# =================== GLOBAL EXCEPTION HANDLER ===================

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """
    Catch-all handler.
    
    Spring Boot: Generic @ExceptionHandler(Exception.class)
    """
    # Log the error
    print(f"Unhandled error: {exc}")
    
    return JSONResponse(
        status_code=500,
        content={
            "error": "INTERNAL_ERROR",
            "message": "An unexpected error occurred",
            "detail": str(exc) if DEBUG else None
        }
    )

# =================== VALIDATION ERROR HANDLER ===================

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    Customize Pydantic validation errors.
    
    Default format is verbose; this simplifies it.
    """
    errors = []
    for error in exc.errors():
        errors.append({
            "field": ".".join(str(loc) for loc in error["loc"]),
            "message": error["msg"],
            "type": error["type"]
        })
    
    return JSONResponse(
        status_code=422,
        content={
            "error": "VALIDATION_ERROR",
            "errors": errors
        }
    )

# =================== ERROR RESPONSE MODEL ===================

class ErrorResponse(BaseModel):
    """Standardized error response."""
    error: str
    message: str
    details: list = []
    path: str = None
    timestamp: str = None

# Use in documentation
@app.get("/items/{id}", responses={
    404: {"model": ErrorResponse, "description": "Item not found"},
    500: {"model": ErrorResponse, "description": "Internal error"}
})
def get_item_documented(id: int):
    """Endpoint with documented error responses."""
    pass
'''
print(ERROR_HANDLING)

# =============================================================================
# PART 7: DATABASE INTEGRATION
# =============================================================================

print("\n" + "█" * 80)
print("PART 7: DATABASE INTEGRATION")
print("█" * 80)

DATABASE = '''
# =================== SQLALCHEMY SETUP ===================

# database.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://user:password@localhost/dbname"
# Or SQLite: "sqlite:///./app.db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# =================== MODELS (Like @Entity) ===================

# models.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

class User(Base):
    """
    SQLAlchemy Model.
    
    Spring Boot: @Entity class
    """
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    username = Column(String, unique=True)
    hashed_password = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship (like @OneToMany)
    items = relationship("Item", back_populates="owner")

class Item(Base):
    __tablename__ = "items"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    owner_id = Column(Integer, ForeignKey("users.id"))
    
    owner = relationship("User", back_populates="items")

# =================== PYDANTIC SCHEMAS ===================

# schemas.py
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

class ItemBase(BaseModel):
    title: str
    description: Optional[str] = None

class ItemCreate(ItemBase):
    pass

class ItemResponse(ItemBase):
    id: int
    owner_id: int
    
    class Config:
        from_attributes = True

class UserBase(BaseModel):
    email: str
    username: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    created_at: datetime
    items: List[ItemResponse] = []
    
    class Config:
        from_attributes = True

# =================== CRUD OPERATIONS (Like @Repository) ===================

# crud.py
from sqlalchemy.orm import Session

def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(User).offset(skip).limit(limit).all()

def create_user(db: Session, user: UserCreate):
    hashed_password = hash_password(user.password)
    db_user = User(
        email=user.email,
        username=user.username,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# =================== DEPENDENCY ===================

# main.py
from fastapi import Depends

def get_db():
    """
    Database session dependency.
    
    Spring Boot: @Transactional
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# =================== ENDPOINTS ===================

@app.post("/users/", response_model=UserResponse)
def create_user_endpoint(user: UserCreate, db: Session = Depends(get_db)):
    """Create new user."""
    db_user = get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return create_user(db=db, user=user)

@app.get("/users/{user_id}", response_model=UserResponse)
def read_user(user_id: int, db: Session = Depends(get_db)):
    """Get user by ID."""
    db_user = get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

# =================== ASYNC DATABASE (Optional) ===================

# For async, use databases or SQLAlchemy 2.0 async
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

async_engine = create_async_engine("postgresql+asyncpg://user:pass@localhost/db")

async def get_async_db():
    async with AsyncSession(async_engine) as session:
        yield session
'''
print(DATABASE)

# =============================================================================
# PART 8: TESTING
# =============================================================================

print("\n" + "█" * 80)
print("PART 8: TESTING")
print("█" * 80)

TESTING = '''
# =================== SETUP ===================

# pip install pytest pytest-asyncio httpx

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# =================== BASIC TESTS ===================

def test_read_root():
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_create_user():
    """Test user creation."""
    response = client.post(
        "/users/",
        json={"email": "test@example.com", "password": "secret123"}
    )
    assert response.status_code == 200
    assert response.json()["email"] == "test@example.com"
    assert "password" not in response.json()  # Not exposed

def test_get_user_not_found():
    """Test 404 response."""
    response = client.get("/users/999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()

# =================== ASYNC TESTS ===================

import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_async_endpoint():
    """Test async endpoint."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/async-endpoint")
    assert response.status_code == 200

# =================== DEPENDENCY OVERRIDE ===================

def override_get_db():
    """Mock database for testing."""
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

def test_with_mock_db():
    """Test with mocked database."""
    response = client.get("/users/")
    assert response.status_code == 200

# =================== MOCKING EXTERNAL SERVICES ===================

from unittest.mock import patch, AsyncMock

def test_with_mocked_llm():
    """Test with mocked LLM call."""
    with patch("services.llm.call_openai") as mock_llm:
        mock_llm.return_value = {"content": "Mocked response"}
        
        response = client.post(
            "/chat",
            json={"message": "Hello"}
        )
        
        assert response.status_code == 200
        assert "Mocked response" in response.json()["response"]

@pytest.mark.asyncio
async def test_async_with_mock():
    """Mock async function."""
    with patch("services.external.fetch_data", new_callable=AsyncMock) as mock:
        mock.return_value = {"data": "mocked"}
        
        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.get("/external-data")
        
        assert response.status_code == 200

# =================== PARAMETRIZED TESTS ===================

@pytest.mark.parametrize("item_id,expected_status", [
    (1, 200),
    (999, 404),
    (-1, 400),
])
def test_get_item_parametrized(item_id, expected_status):
    """Test multiple scenarios."""
    response = client.get(f"/items/{item_id}")
    assert response.status_code == expected_status

# =================== FIXTURES ===================

@pytest.fixture
def test_user():
    """Create test user."""
    return {"email": "fixture@test.com", "password": "test123"}

def test_with_fixture(test_user):
    """Use fixture."""
    response = client.post("/users/", json=test_user)
    assert response.status_code == 200
'''
print(TESTING)

print("\n" + "=" * 80)
print("✅ FastAPI Complete Guide Part 1 Complete!")
print("=" * 80)
