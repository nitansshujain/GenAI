"""
🎨 DESIGN PATTERNS: Java vs Python for AI
==========================================

How design patterns translate from Java to Python,
with AI/ML specific applications.
"""

print("=" * 70)
print("🎨 DESIGN PATTERNS: Java vs Python for AI")
print("=" * 70)

# =============================================================================
# 1. SINGLETON PATTERN
# =============================================================================

print("\n" + "=" * 70)
print("1. SINGLETON PATTERN")
print("=" * 70)

SINGLETON = """
================================================================================
SINGLETON: One Instance Only
================================================================================

USE IN AI:
- LLM client (expensive to create)
- Vector DB connection
- Embedding model (load once)

JAVA:
```java
public class LLMClient {
    private static LLMClient instance;
    
    private LLMClient() { }
    
    public static synchronized LLMClient getInstance() {
        if (instance == null) {
            instance = new LLMClient();
        }
        return instance;
    }
}
```
"""
print(SINGLETON)

SINGLETON_PYTHON = '''
# =================== Python: Module-Level Singleton ===================

# llm_client.py
from openai import OpenAI

# Module-level singleton (Python's most common approach)
_client = None

def get_client():
    global _client
    if _client is None:
        _client = OpenAI()
    return _client

# Usage
client = get_client()

# =================== Python: Class-Based Singleton ===================

class LLMClient:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.client = OpenAI()
        return cls._instance

# Usage
client1 = LLMClient()
client2 = LLMClient()
assert client1 is client2  # Same instance!

# =================== AI Application: Embedding Model Singleton ===================

class EmbeddingModel:
    """Singleton for expensive embedding model."""
    _instance = None
    
    def __new__(cls, model_name: str = "text-embedding-3-small"):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.model_name = model_name
            cls._instance.client = OpenAI()
            print(f"Loaded embedding model: {model_name}")
        return cls._instance
    
    def embed(self, text: str) -> list:
        response = self.client.embeddings.create(
            model=self.model_name,
            input=text
        )
        return response.data[0].embedding

# First call loads model
embedder = EmbeddingModel()  # "Loaded embedding model: ..."
# Second call reuses
embedder2 = EmbeddingModel()  # No output, same instance
'''
print(SINGLETON_PYTHON)

# =============================================================================
# 2. FACTORY PATTERN
# =============================================================================

print("\n" + "=" * 70)
print("2. FACTORY PATTERN")
print("=" * 70)

FACTORY = """
================================================================================
FACTORY: Create Objects Without Specifying Exact Class
================================================================================

USE IN AI:
- Create different LLM clients (OpenAI, Anthropic, local)
- Different embedding models
- Different vector stores

JAVA:
```java
public interface LLMProvider {
    String generate(String prompt);
}

public class LLMFactory {
    public static LLMProvider create(String type) {
        switch(type) {
            case "openai": return new OpenAIProvider();
            case "anthropic": return new AnthropicProvider();
            default: throw new IllegalArgumentException();
        }
    }
}
```
"""
print(FACTORY)

FACTORY_PYTHON = '''
from abc import ABC, abstractmethod
from typing import Dict, Any

# =================== LLM Provider Interface ===================

class LLMProvider(ABC):
    """Abstract base class for LLM providers."""
    
    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        pass
    
    @abstractmethod
    def embed(self, text: str) -> list:
        pass

# =================== Concrete Implementations ===================

class OpenAIProvider(LLMProvider):
    def __init__(self, model: str = "gpt-4"):
        from openai import OpenAI
        self.client = OpenAI()
        self.model = model
    
    def generate(self, prompt: str, **kwargs) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            **kwargs
        )
        return response.choices[0].message.content
    
    def embed(self, text: str) -> list:
        response = self.client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return response.data[0].embedding

class AnthropicProvider(LLMProvider):
    def __init__(self, model: str = "claude-3-opus-20240229"):
        import anthropic
        self.client = anthropic.Anthropic()
        self.model = model
    
    def generate(self, prompt: str, **kwargs) -> str:
        response = self.client.messages.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1024,
            **kwargs
        )
        return response.content[0].text
    
    def embed(self, text: str) -> list:
        # Anthropic doesn't have embeddings, use OpenAI
        raise NotImplementedError("Use OpenAI for embeddings")

# =================== Factory ===================

class LLMFactory:
    """Factory for creating LLM providers."""
    
    _providers: Dict[str, type] = {
        "openai": OpenAIProvider,
        "anthropic": AnthropicProvider,
    }
    
    @classmethod
    def register(cls, name: str, provider_class: type):
        """Register new provider type."""
        cls._providers[name] = provider_class
    
    @classmethod
    def create(cls, provider_type: str, **kwargs) -> LLMProvider:
        """Create provider by type."""
        if provider_type not in cls._providers:
            raise ValueError(f"Unknown provider: {provider_type}")
        
        return cls._providers[provider_type](**kwargs)

# =================== Usage ===================

# Create different providers
openai_llm = LLMFactory.create("openai", model="gpt-4")
claude_llm = LLMFactory.create("anthropic", model="claude-3-opus-20240229")

# Use interchangeably
response = openai_llm.generate("Hello!")
response = claude_llm.generate("Hello!")

# =================== Config-Driven Factory ===================

def create_llm_from_config(config: dict) -> LLMProvider:
    """Create LLM from config file."""
    return LLMFactory.create(
        config["provider"],
        model=config.get("model"),
        **config.get("options", {})
    )

# From config.yaml or environment
config = {"provider": "openai", "model": "gpt-4-turbo"}
llm = create_llm_from_config(config)
'''
print(FACTORY_PYTHON)

# =============================================================================
# 3. STRATEGY PATTERN
# =============================================================================

print("\n" + "=" * 70)
print("3. STRATEGY PATTERN")
print("=" * 70)

STRATEGY = """
================================================================================
STRATEGY: Interchangeable Algorithms
================================================================================

USE IN AI:
- Different chunking strategies
- Different retrieval methods
- Different reranking approaches

JAVA:
```java
public interface ChunkingStrategy {
    List<String> chunk(String text);
}

public class DocumentProcessor {
    private ChunkingStrategy strategy;
    
    public void setStrategy(ChunkingStrategy strategy) {
        this.strategy = strategy;
    }
    
    public List<String> process(String text) {
        return strategy.chunk(text);
    }
}
```
"""
print(STRATEGY)

STRATEGY_PYTHON = '''
from abc import ABC, abstractmethod
from typing import List, Callable

# =================== Chunking Strategies ===================

class ChunkingStrategy(ABC):
    """Abstract chunking strategy."""
    
    @abstractmethod
    def chunk(self, text: str) -> List[str]:
        pass

class FixedSizeChunking(ChunkingStrategy):
    """Chunk by fixed character count."""
    
    def __init__(self, chunk_size: int = 500, overlap: int = 50):
        self.chunk_size = chunk_size
        self.overlap = overlap
    
    def chunk(self, text: str) -> List[str]:
        chunks = []
        start = 0
        while start < len(text):
            end = start + self.chunk_size
            chunks.append(text[start:end])
            start = end - self.overlap
        return chunks

class SentenceChunking(ChunkingStrategy):
    """Chunk by sentences."""
    
    def __init__(self, sentences_per_chunk: int = 5):
        self.sentences_per_chunk = sentences_per_chunk
    
    def chunk(self, text: str) -> List[str]:
        import re
        sentences = re.split(r'(?<=[.!?])\s+', text)
        
        chunks = []
        for i in range(0, len(sentences), self.sentences_per_chunk):
            chunk = ' '.join(sentences[i:i + self.sentences_per_chunk])
            chunks.append(chunk)
        
        return chunks

class SemanticChunking(ChunkingStrategy):
    """Chunk by semantic similarity."""
    
    def __init__(self, embedder, similarity_threshold: float = 0.8):
        self.embedder = embedder
        self.threshold = similarity_threshold
    
    def chunk(self, text: str) -> List[str]:
        # Split into sentences first
        import re
        sentences = re.split(r'(?<=[.!?])\s+', text)
        
        # Group by semantic similarity
        chunks = []
        current_chunk = [sentences[0]]
        
        for sentence in sentences[1:]:
            # Compare with current chunk
            current_embed = self.embedder.embed(' '.join(current_chunk))
            sentence_embed = self.embedder.embed(sentence)
            
            similarity = cosine_similarity(current_embed, sentence_embed)
            
            if similarity > self.threshold:
                current_chunk.append(sentence)
            else:
                chunks.append(' '.join(current_chunk))
                current_chunk = [sentence]
        
        if current_chunk:
            chunks.append(' '.join(current_chunk))
        
        return chunks

# =================== Document Processor ===================

class DocumentProcessor:
    """Processor that uses pluggable chunking strategy."""
    
    def __init__(self, strategy: ChunkingStrategy = None):
        self.strategy = strategy or FixedSizeChunking()
    
    def set_strategy(self, strategy: ChunkingStrategy):
        self.strategy = strategy
    
    def process(self, text: str) -> List[str]:
        return self.strategy.chunk(text)

# =================== Usage ===================

processor = DocumentProcessor()

# Use fixed size
processor.set_strategy(FixedSizeChunking(chunk_size=1000))
chunks = processor.process(document)

# Switch to sentence-based
processor.set_strategy(SentenceChunking(sentences_per_chunk=3))
chunks = processor.process(document)

# =================== Python Alternative: Functions as Strategies ===================

# In Python, you can use functions directly
def fixed_chunk(text: str, size: int = 500) -> List[str]:
    return [text[i:i+size] for i in range(0, len(text), size)]

def sentence_chunk(text: str) -> List[str]:
    import re
    return re.split(r'(?<=[.!?])\s+', text)

class SimpleProcessor:
    def __init__(self, chunker: Callable[[str], List[str]]):
        self.chunker = chunker
    
    def process(self, text: str) -> List[str]:
        return self.chunker(text)

# Usage with functions
processor = SimpleProcessor(fixed_chunk)
processor = SimpleProcessor(lambda t: sentence_chunk(t))
'''
print(STRATEGY_PYTHON)

# =============================================================================
# 4. BUILDER PATTERN
# =============================================================================

print("\n" + "=" * 70)
print("4. BUILDER PATTERN")
print("=" * 70)

BUILDER = """
================================================================================
BUILDER: Construct Complex Objects Step by Step
================================================================================

USE IN AI:
- Build complex prompts
- Configure RAG pipelines
- Set up agent workflows

JAVA:
```java
LLMRequest request = LLMRequest.builder()
    .model("gpt-4")
    .temperature(0.7)
    .maxTokens(1000)
    .systemPrompt("You are helpful")
    .build();
```
"""
print(BUILDER)

BUILDER_PYTHON = '''
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any

# =================== Builder with Dataclass ===================

@dataclass
class RAGConfig:
    """RAG pipeline configuration."""
    
    # Required
    vector_db: str = "chromadb"
    embedding_model: str = "text-embedding-3-small"
    llm_model: str = "gpt-4"
    
    # Optional with defaults
    chunk_size: int = 500
    chunk_overlap: int = 50
    top_k: int = 5
    temperature: float = 0.7
    system_prompt: str = "You are a helpful assistant."
    
    # Additional options
    reranker: Optional[str] = None
    metadata_filters: Dict = field(default_factory=dict)

class RAGConfigBuilder:
    """Builder for RAG configuration."""
    
    def __init__(self):
        self._config = {}
    
    def with_vector_db(self, db: str) -> "RAGConfigBuilder":
        self._config["vector_db"] = db
        return self
    
    def with_embeddings(self, model: str) -> "RAGConfigBuilder":
        self._config["embedding_model"] = model
        return self
    
    def with_llm(self, model: str, temperature: float = 0.7) -> "RAGConfigBuilder":
        self._config["llm_model"] = model
        self._config["temperature"] = temperature
        return self
    
    def with_chunking(self, size: int, overlap: int = 50) -> "RAGConfigBuilder":
        self._config["chunk_size"] = size
        self._config["chunk_overlap"] = overlap
        return self
    
    def with_retrieval(self, top_k: int, reranker: str = None) -> "RAGConfigBuilder":
        self._config["top_k"] = top_k
        self._config["reranker"] = reranker
        return self
    
    def with_system_prompt(self, prompt: str) -> "RAGConfigBuilder":
        self._config["system_prompt"] = prompt
        return self
    
    def build(self) -> RAGConfig:
        return RAGConfig(**self._config)

# =================== Usage ===================

config = (RAGConfigBuilder()
    .with_vector_db("pinecone")
    .with_embeddings("text-embedding-3-large")
    .with_llm("gpt-4-turbo", temperature=0.3)
    .with_chunking(1000, overlap=100)
    .with_retrieval(top_k=10, reranker="cohere")
    .with_system_prompt("Answer based only on provided context.")
    .build())

print(config)

# =================== Prompt Builder (Common in AI) ===================

class PromptBuilder:
    """Build complex prompts step by step."""
    
    def __init__(self):
        self._system = ""
        self._context = ""
        self._examples = []
        self._instructions = []
        self._query = ""
    
    def system(self, prompt: str) -> "PromptBuilder":
        self._system = prompt
        return self
    
    def context(self, context: str) -> "PromptBuilder":
        self._context = context
        return self
    
    def add_example(self, user: str, assistant: str) -> "PromptBuilder":
        self._examples.append({"user": user, "assistant": assistant})
        return self
    
    def add_instruction(self, instruction: str) -> "PromptBuilder":
        self._instructions.append(instruction)
        return self
    
    def query(self, query: str) -> "PromptBuilder":
        self._query = query
        return self
    
    def build(self) -> List[Dict]:
        """Build messages list for API."""
        messages = []
        
        # System message
        system_parts = [self._system]
        if self._instructions:
            system_parts.append("\\nInstructions:")
            system_parts.extend(f"- {i}" for i in self._instructions)
        
        messages.append({
            "role": "system",
            "content": "\\n".join(system_parts)
        })
        
        # Context
        if self._context:
            messages.append({
                "role": "user",
                "content": f"Context:\\n{self._context}"
            })
            messages.append({
                "role": "assistant",
                "content": "I'll use this context to answer your questions."
            })
        
        # Examples (few-shot)
        for ex in self._examples:
            messages.append({"role": "user", "content": ex["user"]})
            messages.append({"role": "assistant", "content": ex["assistant"]})
        
        # Query
        messages.append({"role": "user", "content": self._query})
        
        return messages

# Usage
messages = (PromptBuilder()
    .system("You are a helpful coding assistant.")
    .add_instruction("Use Python 3.10+ syntax")
    .add_instruction("Include type hints")
    .add_example(
        "Write a hello world function",
        "def hello() -> str:\\n    return \\"Hello, World!\\""
    )
    .query("Write a function to calculate factorial")
    .build())
'''
print(BUILDER_PYTHON)

# =============================================================================
# 5. DECORATOR PATTERN
# =============================================================================

print("\n" + "=" * 70)
print("5. DECORATOR PATTERN")
print("=" * 70)

DECORATOR = """
================================================================================
DECORATOR: Add Behavior Without Modifying Original
================================================================================

USE IN AI:
- Add caching to LLM calls
- Add logging/tracing
- Add retry logic
- Add rate limiting

JAVA:
```java
public class CachingLLM implements LLMProvider {
    private LLMProvider wrapped;
    private Cache cache;
    
    public String generate(String prompt) {
        String cached = cache.get(prompt);
        if (cached != null) return cached;
        
        String result = wrapped.generate(prompt);
        cache.put(prompt, result);
        return result;
    }
}
```
"""
print(DECORATOR)

DECORATOR_PYTHON = '''
import functools
import time
from typing import Callable, Any
import hashlib
import json

# =================== Python Decorators (More Idiomatic) ===================

def cache_llm_response(func: Callable) -> Callable:
    """Cache LLM responses by prompt."""
    cache = {}
    
    @functools.wraps(func)
    def wrapper(prompt: str, *args, **kwargs):
        cache_key = hashlib.md5(prompt.encode()).hexdigest()
        
        if cache_key in cache:
            print("Cache hit!")
            return cache[cache_key]
        
        result = func(prompt, *args, **kwargs)
        cache[cache_key] = result
        return result
    
    return wrapper

@cache_llm_response
def generate(prompt: str) -> str:
    # Expensive LLM call
    return client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    ).choices[0].message.content

# =================== Retry Decorator ===================

def retry_with_backoff(max_retries: int = 3, backoff_factor: float = 2):
    """Retry with exponential backoff."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    wait_time = backoff_factor ** attempt
                    print(f"Attempt {attempt + 1} failed, waiting {wait_time}s")
                    time.sleep(wait_time)
            
            raise last_exception
        
        return wrapper
    return decorator

@retry_with_backoff(max_retries=3)
def call_llm(prompt: str) -> str:
    return client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    ).choices[0].message.content

# =================== Logging Decorator ===================

def log_llm_call(func: Callable) -> Callable:
    """Log LLM calls with timing."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        prompt = args[0] if args else kwargs.get("prompt", "")
        
        print(f"LLM Call: {prompt[:50]}...")
        
        try:
            result = func(*args, **kwargs)
            duration = time.time() - start
            print(f"Success in {duration:.2f}s")
            return result
        except Exception as e:
            print(f"Error: {e}")
            raise
    
    return wrapper

# =================== Combining Decorators ===================

@log_llm_call
@retry_with_backoff(max_retries=3)
@cache_llm_response
def smart_generate(prompt: str) -> str:
    """LLM call with caching, retry, and logging."""
    return call_openai(prompt)

# =================== Class-Based Decorator (Java Style) ===================

class CachingWrapper:
    """Wrap any LLM provider with caching."""
    
    def __init__(self, provider: LLMProvider):
        self.provider = provider
        self.cache = {}
    
    def generate(self, prompt: str, **kwargs) -> str:
        cache_key = hashlib.md5(
            json.dumps({"prompt": prompt, **kwargs}).encode()
        ).hexdigest()
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        result = self.provider.generate(prompt, **kwargs)
        self.cache[cache_key] = result
        return result

# Usage
base_llm = OpenAIProvider()
cached_llm = CachingWrapper(base_llm)
'''
print(DECORATOR_PYTHON)

# =============================================================================
# 6. OBSERVER PATTERN
# =============================================================================

print("\n" + "=" * 70)
print("6. OBSERVER PATTERN")
print("=" * 70)

OBSERVER = '''
# =================== Observer for Agent Events ===================

from typing import Callable, List, Dict, Any
from dataclasses import dataclass
from enum import Enum

class EventType(Enum):
    AGENT_START = "agent_start"
    AGENT_END = "agent_end"
    TOOL_CALL = "tool_call"
    LLM_CALL = "llm_call"
    ERROR = "error"

@dataclass
class AgentEvent:
    type: EventType
    data: Dict[str, Any]
    timestamp: float

class AgentEventEmitter:
    """Observable agent that emits events."""
    
    def __init__(self):
        self._listeners: Dict[EventType, List[Callable]] = {}
    
    def on(self, event_type: EventType, callback: Callable):
        """Subscribe to event type."""
        if event_type not in self._listeners:
            self._listeners[event_type] = []
        self._listeners[event_type].append(callback)
    
    def emit(self, event_type: EventType, data: Dict = None):
        """Emit event to all listeners."""
        event = AgentEvent(
            type=event_type,
            data=data or {},
            timestamp=time.time()
        )
        
        for callback in self._listeners.get(event_type, []):
            callback(event)

# =================== Usage ===================

emitter = AgentEventEmitter()

# Subscribe to events
def log_handler(event: AgentEvent):
    print(f"[LOG] {event.type.value}: {event.data}")

def metrics_handler(event: AgentEvent):
    if event.type == EventType.LLM_CALL:
        # Track token usage
        pass

emitter.on(EventType.AGENT_START, log_handler)
emitter.on(EventType.LLM_CALL, log_handler)
emitter.on(EventType.LLM_CALL, metrics_handler)

# Agent emits events
emitter.emit(EventType.AGENT_START, {"agent": "rag_agent"})
emitter.emit(EventType.LLM_CALL, {"model": "gpt-4", "tokens": 500})
'''
print(OBSERVER)

# =============================================================================
# 7. QUICK REFERENCE
# =============================================================================

print("\n" + "=" * 70)
print("7. QUICK REFERENCE")
print("=" * 70)

QUICK_REF = """
================================================================================
DESIGN PATTERNS: JAVA → PYTHON QUICK REFERENCE
================================================================================

┌─────────────────┬─────────────────────┬────────────────────────────────┐
│ Pattern         │ Java                │ Python                         │
├─────────────────┼─────────────────────┼────────────────────────────────┤
│ Singleton       │ private constructor │ Module-level instance          │
│                 │ + static getInstance│ or __new__ override            │
├─────────────────┼─────────────────────┼────────────────────────────────┤
│ Factory         │ Interface + classes │ Dict of classes + create()     │
│                 │                     │ or functions                   │
├─────────────────┼─────────────────────┼────────────────────────────────┤
│ Strategy        │ Interface + impl    │ ABC + subclasses OR            │
│                 │ classes             │ functions as strategies        │
├─────────────────┼─────────────────────┼────────────────────────────────┤
│ Builder         │ Builder class       │ Method chaining or dataclass   │
│                 │ with chaining       │ with builder class             │
├─────────────────┼─────────────────────┼────────────────────────────────┤
│ Decorator       │ Wrapper class       │ @decorator function            │
│                 │ implementing iface  │ (more Pythonic!)               │
├─────────────────┼─────────────────────┼────────────────────────────────┤
│ Observer        │ Listener interface  │ Callbacks in dict              │
│                 │ + add/remove        │ or event emitter               │
└─────────────────┴─────────────────────┴────────────────────────────────┘

KEY INSIGHTS:
- Python has less boilerplate
- Functions can replace classes in many cases
- Decorators are more Pythonic than wrapper classes
- Duck typing means fewer interfaces needed
"""
print(QUICK_REF)

print("\n" + "=" * 70)
print("✅ Design Patterns Comparison Complete!")
print("=" * 70)
