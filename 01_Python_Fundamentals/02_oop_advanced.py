"""
================================================================================
PYTHON OOP & ADVANCED CONCEPTS - For GenAI Engineers
================================================================================

Essential OOP and advanced Python for building LLM applications.

Topics:
1. Classes & Objects
2. Inheritance & Composition
3. Magic Methods (Dunder)
4. Properties & Decorators
5. Abstract Base Classes
6. Dataclasses
7. Type Hints
8. Context Managers
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any, Union, Callable
from functools import wraps
import json

# =============================================================================
# SECTION 1: CLASSES & OBJECTS
# =============================================================================

print("=" * 70)
print("SECTION 1: CLASSES & OBJECTS")
print("=" * 70)

class LLMClient:
    """Basic class representing an LLM client.
    
    Java equivalent:
    public class LLMClient {
        private String model;
        private double temperature;
        
        public LLMClient(String model, double temperature) {...}
    }
    """
    
    # Class variable (shared by all instances)
    api_version = "v1"
    
    def __init__(self, model: str, temperature: float = 0.7):
        """Constructor (like Java constructor)."""
        # Instance variables
        self.model = model
        self.temperature = temperature
        self._request_count = 0  # Private by convention
    
    def generate(self, prompt: str) -> str:
        """Instance method."""
        self._request_count += 1
        return f"[{self.model}] Response to: {prompt[:30]}..."
    
    @classmethod
    def from_config(cls, config: dict) -> "LLMClient":
        """Class method - alternative constructor."""
        return cls(
            model=config.get("model", "gpt-3.5-turbo"),
            temperature=config.get("temperature", 0.7)
        )
    
    @staticmethod
    def validate_temperature(temp: float) -> bool:
        """Static method - no access to instance/class."""
        return 0 <= temp <= 2

# Usage
client = LLMClient("gpt-4", 0.9)
print(f"Client: {client.model}, temp={client.temperature}")
print(f"Generate: {client.generate('What is AI?')}")

# Class method usage
config = {"model": "claude", "temperature": 0.5}
client2 = LLMClient.from_config(config)
print(f"From config: {client2.model}")

# Static method
print(f"Valid temp 0.7: {LLMClient.validate_temperature(0.7)}")


# =============================================================================
# SECTION 2: INHERITANCE
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 2: INHERITANCE")
print("=" * 70)

class BaseLLM:
    """Base class for LLM providers."""
    
    def __init__(self, model: str):
        self.model = model
    
    def generate(self, prompt: str) -> str:
        raise NotImplementedError("Subclass must implement")
    
    def count_tokens(self, text: str) -> int:
        """Default implementation - rough estimate."""
        return len(text.split())

class OpenAILLM(BaseLLM):
    """OpenAI-specific implementation."""
    
    def __init__(self, model: str = "gpt-4"):
        super().__init__(model)  # Call parent constructor
        self.api_key = "sk-..."
    
    def generate(self, prompt: str) -> str:
        return f"[OpenAI/{self.model}] {prompt}"
    
    def count_tokens(self, text: str) -> int:
        # More accurate for OpenAI
        return int(len(text) / 4)

class AnthropicLLM(BaseLLM):
    """Anthropic-specific implementation."""
    
    def generate(self, prompt: str) -> str:
        return f"[Anthropic/{self.model}] {prompt}"

# Polymorphism in action
llms: List[BaseLLM] = [
    OpenAILLM("gpt-4"),
    AnthropicLLM("claude-3")
]

print("Polymorphism:")
for llm in llms:
    print(f"  {llm.generate('Hello')}")


# =============================================================================
# SECTION 3: MAGIC METHODS (DUNDER)
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 3: MAGIC METHODS")
print("=" * 70)

class Message:
    """Message class demonstrating magic methods."""
    
    def __init__(self, role: str, content: str):
        self.role = role
        self.content = content
    
    def __str__(self) -> str:
        """Human-readable string (like Java's toString())."""
        return f"{self.role}: {self.content}"
    
    def __repr__(self) -> str:
        """Developer string (for debugging)."""
        return f"Message(role='{self.role}', content='{self.content}')"
    
    def __len__(self) -> int:
        """len() support."""
        return len(self.content)
    
    def __eq__(self, other) -> bool:
        """Equality check (==)."""
        if not isinstance(other, Message):
            return False
        return self.role == other.role and self.content == other.content
    
    def __hash__(self) -> int:
        """Hash for dict keys/set membership."""
        return hash((self.role, self.content))

msg = Message("user", "What is GenAI?")
print(f"str(): {str(msg)}")
print(f"repr(): {repr(msg)}")
print(f"len(): {len(msg)}")

msg2 = Message("user", "What is GenAI?")
print(f"Equality: {msg == msg2}")


class Conversation:
    """Conversation with iteration support."""
    
    def __init__(self):
        self.messages: List[Message] = []
    
    def add(self, role: str, content: str):
        self.messages.append(Message(role, content))
        return self
    
    def __iter__(self):
        """Make iterable."""
        return iter(self.messages)
    
    def __len__(self):
        return len(self.messages)
    
    def __getitem__(self, index):
        """Index access: conv[0], conv[-1]."""
        return self.messages[index]

conv = Conversation()
conv.add("user", "Hello").add("assistant", "Hi there!")

print("\nConversation iteration:")
for msg in conv:
    print(f"  {msg}")
print(f"First message: {conv[0]}")


# =============================================================================
# SECTION 4: PROPERTIES & DECORATORS
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 4: PROPERTIES & DECORATORS")
print("=" * 70)

# -----------------------------------------------------------------------------
# PROPERTIES (like Java getters/setters)
# -----------------------------------------------------------------------------
class ModelConfig:
    """Config with property validation."""
    
    def __init__(self, model: str, temperature: float = 0.7):
        self._model = model
        self._temperature = temperature
    
    @property
    def temperature(self) -> float:
        """Getter."""
        return self._temperature
    
    @temperature.setter
    def temperature(self, value: float):
        """Setter with validation."""
        if not 0 <= value <= 2:
            raise ValueError(f"Temperature must be 0-2, got {value}")
        self._temperature = value
    
    @property
    def model(self) -> str:
        """Read-only property (no setter)."""
        return self._model

config = ModelConfig("gpt-4", 0.7)
print(f"Temperature: {config.temperature}")
config.temperature = 0.9
print(f"Updated: {config.temperature}")

try:
    config.temperature = 5.0
except ValueError as e:
    print(f"Validation error: {e}")

# -----------------------------------------------------------------------------
# CUSTOM DECORATORS
# -----------------------------------------------------------------------------
print("\n--- DECORATORS ---")

def log_call(func: Callable) -> Callable:
    """Decorator to log function calls."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"  [LOG] Calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"  [LOG] {func.__name__} returned: {result}")
        return result
    return wrapper

@log_call
def add(a: int, b: int) -> int:
    return a + b

result = add(2, 3)

# Decorator with arguments
def retry(max_attempts: int = 3):
    """Decorator factory with arguments."""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"  Attempt {attempt + 1} failed: {e}")
                    if attempt == max_attempts - 1:
                        raise
        return wrapper
    return decorator

@retry(max_attempts=2)
def risky_operation():
    import random
    if random.random() < 0.8:
        raise ConnectionError("Network error")
    return "Success"

try:
    risky_operation()
except ConnectionError:
    print("  All retries failed")


# =============================================================================
# SECTION 5: ABSTRACT BASE CLASSES
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 5: ABSTRACT BASE CLASSES")
print("=" * 70)

class BaseEmbedder(ABC):
    """Abstract base class for embedders.
    
    Like Java's abstract class or interface.
    """
    
    @abstractmethod
    def embed(self, text: str) -> List[float]:
        """Generate embedding. Must be implemented."""
        pass
    
    @abstractmethod
    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """Batch embedding. Must be implemented."""
        pass
    
    def similarity(self, a: List[float], b: List[float]) -> float:
        """Concrete method - cosine similarity."""
        dot = sum(x * y for x, y in zip(a, b))
        mag_a = sum(x ** 2 for x in a) ** 0.5
        mag_b = sum(x ** 2 for x in b) ** 0.5
        return dot / (mag_a * mag_b) if mag_a and mag_b else 0.0


class OpenAIEmbedder(BaseEmbedder):
    """Concrete implementation."""
    
    def __init__(self, model: str = "text-embedding-3-small"):
        self.model = model
    
    def embed(self, text: str) -> List[float]:
        # Simulate embedding
        return [0.1, 0.2, 0.3, 0.4]
    
    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        return [self.embed(t) for t in texts]

embedder = OpenAIEmbedder()
emb = embedder.embed("Hello world")
print(f"Embedding: {emb}")


# =============================================================================
# SECTION 6: DATACLASSES (Python 3.7+)
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 6: DATACLASSES")
print("=" * 70)

@dataclass
class ChatMessage:
    """Dataclass - automatic __init__, __repr__, __eq__, etc.
    
    Like Lombok @Data in Java.
    """
    role: str
    content: str
    name: Optional[str] = None
    
    def to_dict(self) -> dict:
        result = {"role": self.role, "content": self.content}
        if self.name:
            result["name"] = self.name
        return result

msg = ChatMessage(role="user", content="Hello!")
print(f"Message: {msg}")
print(f"To dict: {msg.to_dict()}")


@dataclass
class LLMConfig:
    """Dataclass with defaults and field()."""
    model: str
    temperature: float = 0.7
    max_tokens: int = 1000
    stop_sequences: List[str] = field(default_factory=list)
    
    def __post_init__(self):
        """Validation after initialization."""
        if not 0 <= self.temperature <= 2:
            raise ValueError("Temperature must be 0-2")

config = LLMConfig(model="gpt-4", stop_sequences=["END"])
print(f"Config: {config}")


@dataclass(frozen=True)
class ImmutableConfig:
    """Immutable dataclass - like Java record."""
    model: str
    version: str

immutable = ImmutableConfig("gpt-4", "2024-01")
print(f"Immutable: {immutable}")
# immutable.model = "gpt-5"  # Would raise FrozenInstanceError


# =============================================================================
# SECTION 7: TYPE HINTS
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 7: TYPE HINTS")
print("=" * 70)

from typing import TypeVar, Generic, Literal, TypedDict

# Basic types
def process_prompt(prompt: str, max_length: int = 100) -> str:
    return prompt[:max_length]

# Optional (can be None)
def get_model(name: Optional[str] = None) -> str:
    return name or "gpt-3.5-turbo"

# Union (multiple types)
def handle_input(data: Union[str, List[str]]) -> List[str]:
    if isinstance(data, str):
        return [data]
    return data

# Literal (specific values only)
Role = Literal["system", "user", "assistant"]

def create_message(role: Role, content: str) -> dict:
    return {"role": role, "content": content}

# TypedDict (typed dictionary)
class APIResponse(TypedDict):
    success: bool
    data: Optional[dict]
    error: Optional[str]

def process_response(response: APIResponse) -> str:
    if response["success"]:
        return str(response["data"])
    return f"Error: {response['error']}"

# Generic types
T = TypeVar('T')

class Result(Generic[T]):
    """Generic result wrapper."""
    def __init__(self, value: T, error: Optional[str] = None):
        self.value = value
        self.error = error
    
    def is_success(self) -> bool:
        return self.error is None

result: Result[str] = Result("Hello")
print(f"Result success: {result.is_success()}")


# =============================================================================
# SECTION 8: CONTEXT MANAGERS
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 8: CONTEXT MANAGERS")
print("=" * 70)

class Timer:
    """Context manager for timing code blocks."""
    
    def __enter__(self):
        import time
        self.start = time.time()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        import time
        self.elapsed = time.time() - self.start
        print(f"  Elapsed: {self.elapsed:.4f}s")
        return False  # Don't suppress exceptions

with Timer() as t:
    # Simulate work
    total = sum(range(100000))
    print(f"  Sum: {total}")


# Using contextlib
from contextlib import contextmanager

@contextmanager
def temporary_config(client: LLMClient, **overrides):
    """Temporarily override client config."""
    original = {k: getattr(client, k) for k in overrides}
    try:
        for k, v in overrides.items():
            setattr(client, k, v)
        yield client
    finally:
        for k, v in original.items():
            setattr(client, k, v)

client = LLMClient("gpt-4", 0.7)
print(f"Original temp: {client.temperature}")

with temporary_config(client, temperature=0.0):
    print(f"Inside context: {client.temperature}")

print(f"After context: {client.temperature}")


# =============================================================================
# QUICK REFERENCE
# =============================================================================

print("\n" + "=" * 70)
print("OOP QUICK REFERENCE")
print("=" * 70)

print("""
┌─────────────────────────────────────────────────────────────────────┐
│ PYTHON OOP QUICK REFERENCE                                          │
├─────────────────────────────────────────────────────────────────────┤
│ CLASS BASICS:                                                       │
│   __init__(self)        - constructor                               │
│   @classmethod          - alternative constructor                   │
│   @staticmethod         - utility function                          │
│   @property             - getter/setter                             │
├─────────────────────────────────────────────────────────────────────┤
│ MAGIC METHODS:                                                      │
│   __str__  → str(obj)        __repr__ → repr(obj)                   │
│   __len__  → len(obj)        __iter__ → for x in obj                │
│   __eq__   → obj1 == obj2    __hash__ → hash(obj)                   │
│   __getitem__ → obj[key]     __call__ → obj()                       │
├─────────────────────────────────────────────────────────────────────┤
│ INHERITANCE:                                                        │
│   class Child(Parent):       - single inheritance                   │
│   super().__init__()         - call parent constructor              │
│   ABC, @abstractmethod       - abstract classes                     │
├─────────────────────────────────────────────────────────────────────┤
│ DATACLASS:                                                          │
│   @dataclass                 - auto __init__, __repr__, __eq__      │
│   @dataclass(frozen=True)    - immutable                            │
│   field(default_factory=)    - mutable defaults                     │
├─────────────────────────────────────────────────────────────────────┤
│ TYPE HINTS:                                                         │
│   Optional[T]  = T | None    Union[A, B] = A or B                   │
│   List[T], Dict[K,V]         Literal["a", "b"]                      │
│   TypedDict, Generic[T]                                             │
└─────────────────────────────────────────────────────────────────────┘
""")

print("\n✅ Python OOP & Advanced Complete!")
