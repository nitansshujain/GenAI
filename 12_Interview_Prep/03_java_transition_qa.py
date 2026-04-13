"""
🎯 JAVA TO GENAI TRANSITION - INTERVIEW QUESTIONS
===================================================

50+ Questions specifically for Java developers transitioning to GenAI roles.
These questions bridge your Java experience with GenAI requirements.
"""

print("=" * 80)
print("🎯 JAVA TO GENAI TRANSITION - INTERVIEW QUESTIONS")
print("=" * 80)

# =============================================================================
# SECTION 1: JAVA vs PYTHON BASICS (10 Questions)
# =============================================================================

SECTION_1 = """
================================================================================
📚 SECTION 1: JAVA vs PYTHON BASICS
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1: What are the key differences between Java and Python?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
| Aspect          | Java                    | Python                    |
|-----------------|-------------------------|---------------------------|
| Typing          | Static, required        | Dynamic, optional hints   |
| Compilation     | Compiled to bytecode    | Interpreted               |
| Syntax          | Verbose, braces {}      | Concise, indentation      |
| Execution       | JVM                     | Python interpreter        |
| Null handling   | null, NullPointerExc    | None, more forgiving      |
| Threading       | True multithreading     | GIL limits threading      |
| Memory          | Manual with GC          | Automatic GC              |
| Speed           | Generally faster        | Slower, but NumPy helps   |

For GenAI: Python is preferred due to:
- All major AI libraries (PyTorch, TensorFlow) are Python-first
- Faster prototyping
- Better notebook support (Jupyter)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q2: How does exception handling differ between Java and Python?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
JAVA:
- Has checked exceptions (must declare/catch)
- throws clause required
- More verbose

PYTHON:
- No checked exceptions (all are "unchecked")
- No throws clause
- try/except/else/finally

Java:
```java
public void readFile() throws IOException {
    try {
        // code
    } catch (FileNotFoundException e) {
        // handle
    }
}
```

Python:
```python
def read_file():
    try:
        # code
    except FileNotFoundError as e:
        # handle
    else:
        # no exception
    finally:
        # always runs
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q3: Explain Python's GIL and how it differs from Java threading.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
GIL (Global Interpreter Lock):
- Python allows only ONE thread to execute Python bytecode at a time
- Limits true parallel execution of Python code
- Does NOT affect I/O-bound operations

Java:
- True multithreading with no GIL
- Multiple threads can execute simultaneously on multiple cores

IMPLICATIONS FOR GENAI:
- For I/O-bound (API calls): Python async/await works great!
- For CPU-bound (matrix ops): NumPy/PyTorch release GIL during C operations
- Use multiprocessing for CPU-bound parallelism in Python

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q4: How do you handle null/None in Python vs Java?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
JAVA:
- null reference
- NullPointerException common
- Optional<T> for explicit null handling
- @Nullable/@NonNull annotations

PYTHON:
- None is a singleton object
- Use `is None` for comparison (not ==)
- Optional[T] type hint
- No NullPointerException (AttributeError instead)

Best practice in Python:
```python
# Check for None
if value is None:
    handle_none()

# Type hints
from typing import Optional
def func(param: Optional[str] = None) -> Optional[int]:
    ...

# Walrus operator (Python 3.8+)
if (result := get_value()) is not None:
    process(result)
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q5: Compare Java streams with Python comprehensions and generators.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
JAVA STREAMS:
```java
List<Integer> squares = numbers.stream()
    .filter(n -> n > 0)
    .map(n -> n * n)
    .collect(Collectors.toList());
```

PYTHON LIST COMPREHENSION:
```python
squares = [n * n for n in numbers if n > 0]
```

PYTHON GENERATOR (lazy, like Stream):
```python
squares = (n * n for n in numbers if n > 0)
```

Key difference:
- List comprehension: Creates list immediately (eager)
- Generator expression: Produces on demand (lazy, like Java Stream)

Use generators for large datasets in GenAI (processing embeddings, etc.)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q6: What is the equivalent of Java's interface in Python?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Python uses:
1. Abstract Base Classes (ABC) - most similar to interface
2. Duck typing - "if it walks like a duck..."
3. Protocol (Python 3.8+) - structural typing

ABC (like Java interface):
```python
from abc import ABC, abstractmethod

class Repository(ABC):
    @abstractmethod
    def find_by_id(self, id: int) -> dict:
        pass
    
    @abstractmethod
    def save(self, entity: dict) -> dict:
        pass

class UserRepository(Repository):
    def find_by_id(self, id: int) -> dict:
        return {"id": id}
    
    def save(self, entity: dict) -> dict:
        return entity
```

Protocol (structural typing):
```python
from typing import Protocol

class Readable(Protocol):
    def read(self) -> str: ...

def process(obj: Readable):
    # Any object with read() method works!
    return obj.read()
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q7: How do you handle async/concurrent operations in Python vs Java?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
JAVA:
- CompletableFuture
- ExecutorService
- Project Reactor (WebFlux)

PYTHON:
- asyncio + async/await
- concurrent.futures
- No need for reactive streams (async/await is simpler)

Python async (very common in GenAI):
```python
import asyncio
import httpx

async def call_llm(prompt: str) -> str:
    async with httpx.AsyncClient() as client:
        response = await client.post(url, json={"prompt": prompt})
        return response.json()

async def parallel_calls(prompts: list) -> list:
    # Like CompletableFuture.allOf()
    tasks = [call_llm(p) for p in prompts]
    return await asyncio.gather(*tasks)
```

KEY FOR GENAI: Python async is perfect for parallel LLM API calls!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q8: What is Python's equivalent of Maven/Gradle?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
| Java          | Python           |
|---------------|------------------|
| Maven/Gradle  | pip + venv       |
| pom.xml       | requirements.txt |
| mvn install   | pip install -r   |
| mvn clean     | rm -rf venv      |
| mvn test      | pytest           |
| .m2 repository| ~/.cache/pip     |

Modern Python (like Gradle):
- Poetry (most popular)
- pyproject.toml (like build.gradle)

Setup environment:
```bash
# Like creating a new Maven project
python -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt

# Or with Poetry
poetry init
poetry add fastapi
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q9: How is testing different in Python vs Java?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
| Java (JUnit/TestNG)    | Python (pytest)          |
|------------------------|--------------------------|
| @Test                  | def test_xxx():          |
| @BeforeEach            | @pytest.fixture          |
| @Mock                  | @patch / Mock()          |
| assertEquals()         | assert x == y            |
| @MockBean              | @patch / Depends()       |
| Mockito                | unittest.mock / pytest-mock |

Python test example:
```python
import pytest
from unittest.mock import patch, Mock

def test_user_creation():
    result = create_user({"name": "Test"})
    assert result["name"] == "Test"

@pytest.fixture
def mock_db():
    # Like @BeforeEach
    yield Mock()

@patch("app.services.external_api")
def test_with_mock(mock_api):
    # Like @MockBean
    mock_api.return_value = {"data": "mocked"}
    result = call_service()
    assert result["data"] == "mocked"
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q10: Explain Python decorators vs Java annotations.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
KEY DIFFERENCE:
- Java annotations: METADATA (processed at compile/runtime)
- Python decorators: FUNCTIONS that modify other functions

Java annotation:
```java
@Transactional  // Metadata, AOP intercepts at runtime
public void doSomething() {}
```

Python decorator:
```python
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"Took: {time.time() - start}s")
        return result
    return wrapper

@timer  # Actually wraps the function!
def do_something():
    pass
```

FastAPI uses decorators like Spring annotations:
```python
@app.get("/users/{id}")  # Like @GetMapping
@cache(ttl=300)          # Like @Cacheable
@retry(max_attempts=3)   # Like @Retryable
async def get_user(id: int):
    ...
```
"""

print(SECTION_1)

# =============================================================================
# SECTION 2: SPRING BOOT vs FASTAPI (10 Questions)
# =============================================================================

SECTION_2 = """
================================================================================
📚 SECTION 2: SPRING BOOT vs FASTAPI
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q11: Compare dependency injection in Spring Boot vs FastAPI.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
SPRING BOOT (@Autowired):
```java
@Service
public class UserService {
    @Autowired
    private UserRepository repo;
}
```

FASTAPI (Depends):
```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/users/{id}")
def get_user(id: int, db: Session = Depends(get_db)):
    return db.query(User).get(id)
```

Key differences:
- FastAPI DI is explicit (you see what's injected)
- FastAPI uses Python generators for lifecycle
- Same concept: Request-scoped, singleton possible

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q12: How is request validation different (Bean Validation vs Pydantic)?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
SPRING BOOT (Bean Validation):
```java
public class UserDTO {
    @NotNull
    @Size(min = 1, max = 100)
    private String name;
    
    @Email
    private String email;
}

@PostMapping
public User create(@Valid @RequestBody UserDTO dto) {}
```

FASTAPI (Pydantic):
```python
from pydantic import BaseModel, Field, EmailStr

class UserCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    
    class Config:
        extra = "forbid"  # Reject unknown fields

@app.post("/users")
def create(user: UserCreate):  # Auto-validated!
    ...
```

Pydantic advantages:
- Validation is automatic (no @Valid needed)
- Better error messages
- Type coercion built-in
- Used by LLM libraries for structured outputs

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q13: How do you handle global exception handling?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
SPRING BOOT (@ControllerAdvice):
```java
@ControllerAdvice
public class GlobalExceptionHandler {
    @ExceptionHandler(NotFoundException.class)
    public ResponseEntity<Error> handleNotFound(NotFoundException e) {
        return ResponseEntity.status(404).body(new Error(e.getMessage()));
    }
}
```

FASTAPI (exception_handler):
```python
from fastapi import HTTPException

@app.exception_handler(ValueError)
async def value_error_handler(request, exc):
    return JSONResponse(
        status_code=400,
        content={"error": str(exc)}
    )

# Or use HTTPException directly
@app.get("/users/{id}")
def get_user(id: int):
    user = db.get(id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q14: Compare Spring Data JPA with SQLAlchemy.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
| Spring Data JPA        | SQLAlchemy                    |
|------------------------|-------------------------------|
| @Entity                | class User(Base):             |
| @Id @GeneratedValue    | Column(primary_key=True)      |
| @OneToMany             | relationship()                |
| JpaRepository          | Session                       |
| findByEmail()          | session.query().filter()      |
| @Query (JPQL)          | session.execute(text())       |

SQLAlchemy example:
```python
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import Session

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, index=True)
    name = Column(String)

# Repository pattern
class UserRepository:
    def __init__(self, db: Session):
        self.db = db
    
    def find_by_email(self, email: str) -> User:
        return self.db.query(User).filter(User.email == email).first()
    
    def save(self, user: User) -> User:
        self.db.add(user)
        self.db.commit()
        return user
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q15: How is configuration management different?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
SPRING BOOT:
- application.yml / application.properties
- @Value("${prop}") or @ConfigurationProperties
- Spring profiles (application-dev.yml)

FASTAPI:
- .env file + pydantic-settings
- Environment variables
- No built-in profiles (use env vars)

```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    openai_api_key: str
    debug: bool = False
    
    class Config:
        env_file = ".env"

settings = Settings()
# Access: settings.openai_api_key
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q16-Q20: More Framework Questions
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Q16: How do you implement caching (like @Cacheable)?
Answer: Use cachetools or redis-py, or implement as a decorator

Q17: How do you handle background tasks (like @Async)?
Answer: FastAPI BackgroundTasks or Celery for heavy work

Q18: How do you implement security (like Spring Security)?
Answer: FastAPI security utilities + python-jose for JWT

Q19: How do you handle API versioning?
Answer: Prefix routers (/api/v1, /api/v2) or headers

Q20: How do you implement health checks (like Actuator)?
Answer: Custom /health endpoint, or fastapi-health library
"""

print(SECTION_2)

# =============================================================================
# SECTION 3: YOUR EXPERIENCE QUESTIONS (10 Questions)
# =============================================================================

SECTION_3 = """
================================================================================
📚 SECTION 3: LEVERAGING YOUR EXPERIENCE
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q21: How would your microservices experience help in building AI systems?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER (Tailored to YOUR resume):
Your experience directly applies:

1. ARCHITECTURE SKILLS:
   - Designing APIs for 130M+ users → Scaling AI APIs
   - Rate limiting → LLM rate limiting
   - Circuit breakers → LLM fallback patterns

2. KAFKA EXPERIENCE (AT&T project):
   - Event-driven AI pipelines
   - Real-time inference with Kafka
   - Async processing of AI requests

3. CI/CD KNOWLEDGE (Jenkins):
   - ML model deployment pipelines
   - A/B testing AI models
   - Automated evaluation

4. AWS EXPERIENCE:
   - Serverless AI (Lambda + SageMaker)
   - CloudWatch for AI monitoring
   - S3 for embedding storage

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q22: How would you design a production AI system with your background?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Using your skills:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                     PRODUCTION AI ARCHITECTURE                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  [API Gateway] ──────► [FastAPI Service] ◄──── Your Spring Boot experience  │
│       │                      │                                              │
│       ▼                      ▼                                              │
│  [Rate Limiter]        [LLM Router]                                         │
│       │                   │  │  │                                           │
│       │                   ▼  ▼  ▼                                           │
│       │           [GPT-4][Claude][Fallback] ◄── Circuit breaker pattern     │
│       │                   │                                                 │
│       ▼                   ▼                                                 │
│  [Redis Cache] ◄────► [Vector DB] ◄──── Your Couchbase experience          │
│       │                   │                                                 │
│       ▼                   ▼                                                 │
│  [Kafka Events] ────► [Analytics] ◄──── Your Kafka experience              │
│                          │                                                  │
│                          ▼                                                  │
│                   [Monitoring] ◄──── Your CloudWatch experience             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q23: How does your billing system experience apply to AI cost management?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Your T-Mobile billing experience (130M+ users) applies to:

1. TOKEN TRACKING (like call billing):
   - Track tokens per user/API call
   - Set usage limits
   - Implement quotas

2. COST OPTIMIZATION:
   - Route to cheaper models when possible
   - Cache frequent queries
   - Batch requests

3. USAGE ANALYTICS:
   - Per-customer AI usage
   - Cost allocation
   - Trend analysis

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q24-Q30: More Experience-Based Questions
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Q24: How would you use Kafka for real-time AI inference?
Answer: Stream user queries → AI service → Store results → Analytics

Q25: How does your Kubernetes experience help with AI deployment?
Answer: Same deployment patterns, plus GPU node pools for inference

Q26: How would you implement monitoring for AI systems?
Answer: CloudWatch + custom metrics for latency, tokens, errors

Q27: How would you handle AI service failures?
Answer: Circuit breaker + fallback models + graceful degradation

Q28: How would you implement A/B testing for AI?
Answer: Feature flags + routing percentage + metrics comparison

Q29: How do you ensure AI API reliability?
Answer: Load balancing + retries + caching + multiple providers

Q30: How do you debug distributed AI systems?
Answer: Distributed tracing + logging + token tracking
"""

print(SECTION_3)

# =============================================================================
# SECTION 4: GENAI SPECIFIC (20 Questions)
# =============================================================================

SECTION_4 = """
================================================================================
📚 SECTION 4: GENAI SPECIFIC QUESTIONS
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q31: Why is Python preferred for GenAI over Java?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
1. ECOSYSTEM: PyTorch, TensorFlow, LangChain are Python-first
2. RAPID PROTOTYPING: No compile step, faster iteration
3. DATA SCIENCE: NumPy, Pandas, Jupyter notebooks
4. COMMUNITY: Most AI research is in Python
5. LLM SDKS: OpenAI, Anthropic have best Python support

Note: Production systems often have Java/Go services calling Python AI!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q32: How do you build a RAG system?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
RAG = Retrieval Augmented Generation

Pipeline:
1. INGESTION: Load docs → Chunk → Embed → Store in vector DB
2. QUERY: Embed query → Search similar chunks → Build prompt → LLM

Like your microservices:
- Documents = Data source
- Embeddings = Index/Cache
- Vector DB = Database
- LLM = Business logic

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q33-Q50: More GenAI Questions
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Q33: What is function calling in LLMs?
Q34: How do you implement streaming responses?
Q35: What is temperature in LLMs?
Q36: How do you handle context window limits?
Q37: What is Chain of Thought prompting?
Q38: How do you evaluate LLM outputs?
Q39: What is LangGraph used for?
Q40: How do you implement AI agents?
Q41: What is LoRA fine-tuning?
Q42: How do you reduce hallucination?
Q43: What is a vector database?
Q44: How do you choose embedding models?
Q45: What is semantic chunking?
Q46: How do you implement guardrails?
Q47: What is prompt injection?
Q48: How do you cache LLM responses?
Q49: How do you monitor AI systems?
Q50: How do you implement multi-agent systems?

(Detailed answers in GenAI_Roadmap/interview_questions.py)
"""

print(SECTION_4)

# =============================================================================
# SUMMARY
# =============================================================================

SUMMARY = """
================================================================================
📋 INTERVIEW PREPARATION SUMMARY
================================================================================

YOUR STRENGTHS AS A JAVA DEVELOPER:
✅ Strong system design skills
✅ Production experience (130M+ users)
✅ DevOps expertise (K8s, Docker, CI/CD)
✅ Distributed systems (Kafka, microservices)
✅ Problem solving (AIR 20 NIMCET)

WHAT TO EMPHASIZE IN INTERVIEWS:
1. "I've built production systems at scale"
2. "Architecture patterns transfer directly"
3. "I understand distributed systems challenges"
4. "I'm learning Python/GenAI rapidly"

WHAT TO PREPARE:
1. Python syntax fluency
2. FastAPI basics
3. LLM fundamentals (tokens, prompts, function calling)
4. RAG concepts
5. Basic agent patterns

PRACTICE:
- Build a simple RAG system
- Create a FastAPI + LLM service
- Implement Kafka producer/consumer in Python
- Convert a Spring Boot pattern to FastAPI

================================================================================
Good luck! Your experience is valuable - just bridge it to GenAI! 🚀
================================================================================
"""

print(SUMMARY)
