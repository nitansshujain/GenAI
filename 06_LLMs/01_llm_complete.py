"""
================================================================================
LARGE LANGUAGE MODELS (LLMs) - Complete Guide
================================================================================

Covers:
1. LLM Fundamentals
2. OpenAI API Usage
3. Streaming Responses
4. Function/Tool Calling
5. Embeddings
6. Best Practices
"""

print("=" * 70)
print("LARGE LANGUAGE MODELS - Complete Guide")
print("=" * 70)

import json
import time
from dataclasses import dataclass
from typing import List, Dict, Any, Optional, Generator


# =============================================================================
# SECTION 1: LLM FUNDAMENTALS
# =============================================================================

LLM_FUNDAMENTALS = """
================================================================================
SECTION 1: LLM FUNDAMENTALS
================================================================================

WHAT IS AN LLM?
━━━━━━━━━━━━━━━
Large Language Model - neural network trained on massive text data
to predict the next token in a sequence.

KEY CONCEPTS:
━━━━━━━━━━━━━
1. TOKENS: Subword units (~4 chars, ~0.75 words)
2. CONTEXT WINDOW: Max tokens in one call (input + output)
3. TEMPERATURE: Controls randomness (0=deterministic, 1=creative)
4. TOP_P: Nucleus sampling (consider top p% probability mass)
5. MAX_TOKENS: Limit on output length

MODEL COMPARISON:
━━━━━━━━━━━━━━━━━
Model              Context    Input$/1M   Output$/1M
GPT-4o             128K       $2.50       $10.00
GPT-4-turbo        128K       $10.00      $30.00
GPT-3.5-turbo      16K        $0.50       $1.50
Claude 3 Opus      200K       $15.00      $75.00
Claude 3 Sonnet    200K       $3.00       $15.00

MESSAGE ROLES:
━━━━━━━━━━━━━━
- system: Sets behavior, personality, constraints
- user: Human input
- assistant: Model response
- tool: Tool/function results
"""
print(LLM_FUNDAMENTALS)


# =============================================================================
# SECTION 2: OPENAI API USAGE
# =============================================================================

OPENAI_API = """
================================================================================
SECTION 2: OPENAI API USAGE
================================================================================

INSTALLATION:
  pip install openai

SETUP:
  from openai import OpenAI
  client = OpenAI(api_key="sk-...")
  
  # Or use environment variable
  # export OPENAI_API_KEY="sk-..."
"""
print(OPENAI_API)

print(">>> OpenAI API Examples")
print("-" * 40)


# Mock OpenAI client for demonstration
@dataclass
class MockMessage:
    role: str
    content: str


@dataclass
class MockChoice:
    message: MockMessage
    index: int = 0
    finish_reason: str = "stop"


@dataclass
class MockUsage:
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


@dataclass
class MockResponse:
    choices: List[MockChoice]
    usage: MockUsage
    model: str = "gpt-4"
    id: str = "mock-id"


class MockOpenAI:
    """Mock OpenAI client for demonstration."""
    
    class Chat:
        class Completions:
            @staticmethod
            def create(model: str, messages: List[Dict], **kwargs) -> MockResponse:
                # Mock response
                user_msg = messages[-1]["content"] if messages else ""
                response_text = f"[Mock response to: {user_msg[:50]}...]"
                
                return MockResponse(
                    choices=[MockChoice(
                        message=MockMessage(role="assistant", content=response_text)
                    )],
                    usage=MockUsage(
                        prompt_tokens=len(user_msg.split()) * 2,
                        completion_tokens=10,
                        total_tokens=len(user_msg.split()) * 2 + 10
                    )
                )
    
    def __init__(self):
        self.chat = self.Chat()
        self.chat.completions = self.Chat.Completions()


# Basic chat completion
print("1. Basic Chat Completion:")
print("-" * 30)

client = MockOpenAI()

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is machine learning?"}
]

response = client.chat.completions.create(
    model="gpt-4",
    messages=messages
)

print(f"Response: {response.choices[0].message.content}")
print(f"Tokens used: {response.usage.total_tokens}")


# =============================================================================
# SECTION 3: CONVERSATION MANAGEMENT
# =============================================================================

CONVERSATION = """
================================================================================
SECTION 3: CONVERSATION MANAGEMENT
================================================================================

MAINTAINING CONTEXT:
━━━━━━━━━━━━━━━━━━━━
Include full conversation history in each request.
Model is stateless - must send all context each time.

CONVERSATION STRUCTURE:
━━━━━━━━━━━━━━━━━━━━━━━
messages = [
    {"role": "system", "content": "..."},      # Always first
    {"role": "user", "content": "..."},        # User turn 1
    {"role": "assistant", "content": "..."},   # Assistant turn 1
    {"role": "user", "content": "..."},        # User turn 2
    {"role": "assistant", "content": "..."},   # Assistant turn 2
    ...
]
"""
print(CONVERSATION)

print(">>> Conversation Management Example")
print("-" * 40)


class ConversationManager:
    """Manage conversation history with an LLM."""
    
    def __init__(self, system_prompt: str, max_history: int = 20):
        self.system_prompt = system_prompt
        self.max_history = max_history
        self.history: List[Dict[str, str]] = []
    
    def add_user_message(self, content: str):
        """Add user message to history."""
        self.history.append({"role": "user", "content": content})
        self._trim_history()
    
    def add_assistant_message(self, content: str):
        """Add assistant message to history."""
        self.history.append({"role": "assistant", "content": content})
        self._trim_history()
    
    def _trim_history(self):
        """Keep only recent messages to fit context window."""
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]
    
    def get_messages(self) -> List[Dict[str, str]]:
        """Get full message list for API call."""
        return [
            {"role": "system", "content": self.system_prompt}
        ] + self.history
    
    def clear(self):
        """Clear conversation history."""
        self.history = []


# Demo
conv = ConversationManager("You are a Python tutor.")
conv.add_user_message("What is a list?")
conv.add_assistant_message("A list is a mutable sequence...")
conv.add_user_message("How do I add items?")

print(f"Messages for API: {len(conv.get_messages())} messages")
for msg in conv.get_messages():
    print(f"  [{msg['role']}]: {msg['content'][:30]}...")


# =============================================================================
# SECTION 4: STREAMING RESPONSES
# =============================================================================

STREAMING = """
================================================================================
SECTION 4: STREAMING RESPONSES
================================================================================

WHY STREAMING:
━━━━━━━━━━━━━━
- Better UX (see response as it generates)
- Lower perceived latency
- Can stop early if needed

IMPLEMENTATION:
━━━━━━━━━━━━━━━
stream = client.chat.completions.create(
    model="gpt-4",
    messages=[...],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
"""
print(STREAMING)

print(">>> Streaming Example")
print("-" * 40)


def mock_stream_response(text: str) -> Generator[str, None, None]:
    """Mock streaming response."""
    words = text.split()
    for word in words:
        yield word + " "
        time.sleep(0.01)  # Simulate delay


print("Streaming: ", end="")
for chunk in mock_stream_response("This is a streaming response from the LLM."):
    print(chunk, end="", flush=True)
print()


# =============================================================================
# SECTION 5: FUNCTION/TOOL CALLING
# =============================================================================

FUNCTION_CALLING = """
================================================================================
SECTION 5: FUNCTION/TOOL CALLING
================================================================================

FLOW:
━━━━━
1. Define tools with JSON schema
2. Send user query + tools to LLM
3. LLM returns function call (name + args)
4. Execute function locally
5. Send result back to LLM
6. LLM generates final response

TOOL DEFINITION:
━━━━━━━━━━━━━━━━
{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get current weather for a location",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "City name"
                }
            },
            "required": ["location"]
        }
    }
}
"""
print(FUNCTION_CALLING)

print(">>> Function Calling Example")
print("-" * 40)


# Define tools
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather for a location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {"type": "string", "description": "City name"},
                    "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]}
                },
                "required": ["location"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_database",
            "description": "Search for information in database",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query"},
                    "limit": {"type": "integer", "description": "Max results"}
                },
                "required": ["query"]
            }
        }
    }
]

# Implement tools
def get_weather(location: str, unit: str = "celsius") -> str:
    """Mock weather function."""
    return json.dumps({
        "location": location,
        "temperature": 22,
        "unit": unit,
        "condition": "sunny"
    })

def search_database(query: str, limit: int = 5) -> str:
    """Mock search function."""
    return json.dumps({
        "query": query,
        "results": [f"Result {i} for '{query}'" for i in range(min(limit, 3))]
    })

# Tool registry
tool_functions = {
    "get_weather": get_weather,
    "search_database": search_database
}

def execute_tool(name: str, arguments: Dict) -> str:
    """Execute a tool by name."""
    if name in tool_functions:
        return tool_functions[name](**arguments)
    return json.dumps({"error": f"Unknown tool: {name}"})

# Demo
print("Tool definitions:")
print(f"  {tools[0]['function']['name']}: {tools[0]['function']['description']}")
print(f"  {tools[1]['function']['name']}: {tools[1]['function']['description']}")

result = execute_tool("get_weather", {"location": "Tokyo"})
print(f"\nTool execution result: {result}")


# =============================================================================
# SECTION 6: STRUCTURED OUTPUT
# =============================================================================

STRUCTURED_OUTPUT = """
================================================================================
SECTION 6: STRUCTURED OUTPUT
================================================================================

METHODS:
━━━━━━━━
1. JSON MODE:
   response_format={"type": "json_object"}

2. PYDANTIC PARSING (OpenAI):
   response_format=MyPydanticModel

3. FUNCTION CALLING:
   Force output schema via tools

4. PROMPT ENGINEERING:
   "Return as JSON: {schema}"
"""
print(STRUCTURED_OUTPUT)

print(">>> Structured Output Example")
print("-" * 40)


# Using dataclass for structure
@dataclass
class ExtractedEntity:
    name: str
    type: str
    confidence: float


def parse_entities(response: str) -> List[ExtractedEntity]:
    """Parse JSON response into entities."""
    try:
        data = json.loads(response)
        return [ExtractedEntity(**e) for e in data.get("entities", [])]
    except (json.JSONDecodeError, KeyError, TypeError):
        return []


# Mock response
mock_json_response = '''
{
    "entities": [
        {"name": "Apple", "type": "COMPANY", "confidence": 0.95},
        {"name": "Tim Cook", "type": "PERSON", "confidence": 0.92}
    ]
}
'''

entities = parse_entities(mock_json_response)
print(f"Extracted {len(entities)} entities:")
for e in entities:
    print(f"  - {e.name} ({e.type}): {e.confidence:.0%}")


# =============================================================================
# SECTION 7: EMBEDDINGS
# =============================================================================

EMBEDDINGS = """
================================================================================
SECTION 7: EMBEDDINGS
================================================================================

WHAT ARE EMBEDDINGS:
━━━━━━━━━━━━━━━━━━━━
Dense vector representations of text.
Similar texts → similar vectors (close in vector space).

USE CASES:
━━━━━━━━━━
- Semantic search
- RAG retrieval
- Clustering
- Classification

MODELS:
━━━━━━━
- text-embedding-3-small (1536 dims, cheaper)
- text-embedding-3-large (3072 dims, better)
- text-embedding-ada-002 (legacy)

API:
━━━━
response = client.embeddings.create(
    model="text-embedding-3-small",
    input="Your text here"
)
embedding = response.data[0].embedding  # List[float]
"""
print(EMBEDDINGS)

print(">>> Embeddings Example")
print("-" * 40)


def mock_embedding(text: str, dims: int = 8) -> List[float]:
    """Generate mock embedding (deterministic based on text)."""
    import hashlib
    # Use hash for reproducibility
    h = hashlib.md5(text.encode()).hexdigest()
    values = [int(h[i:i+2], 16) / 255.0 for i in range(0, min(len(h), dims*2), 2)]
    # Normalize
    norm = sum(v*v for v in values) ** 0.5
    return [v/norm for v in values]


def cosine_similarity(a: List[float], b: List[float]) -> float:
    """Compute cosine similarity."""
    dot = sum(x*y for x, y in zip(a, b))
    norm_a = sum(x*x for x in a) ** 0.5
    norm_b = sum(x*x for x in b) ** 0.5
    return dot / (norm_a * norm_b)


# Demo embeddings
texts = [
    "Machine learning is great",
    "ML is awesome",
    "I love pizza"
]

embeddings = [mock_embedding(t) for t in texts]

print("Similarity matrix:")
for i, t1 in enumerate(texts):
    for j, t2 in enumerate(texts):
        sim = cosine_similarity(embeddings[i], embeddings[j])
        print(f"  '{t1[:20]}' vs '{t2[:20]}': {sim:.2f}")


# =============================================================================
# SECTION 8: ERROR HANDLING & BEST PRACTICES
# =============================================================================

BEST_PRACTICES = """
================================================================================
SECTION 8: BEST PRACTICES
================================================================================

ERROR HANDLING:
━━━━━━━━━━━━━━━
- RateLimitError: Implement exponential backoff
- APIError: Retry with backoff
- InvalidRequestError: Check inputs, don't retry
- AuthenticationError: Check API key

BEST PRACTICES:
━━━━━━━━━━━━━━━
1. Set max_tokens to control costs
2. Use streaming for better UX
3. Implement retry with backoff
4. Cache repeated queries
5. Monitor token usage
6. Use appropriate temperature
7. Validate outputs before using
8. Handle edge cases gracefully

COST OPTIMIZATION:
━━━━━━━━━━━━━━━━━━
1. Use smaller models when possible
2. Reduce prompt length
3. Cache responses
4. Batch requests
5. Set reasonable max_tokens
"""
print(BEST_PRACTICES)

print(">>> Retry with Backoff Example")
print("-" * 40)


import random

def call_with_retry(func, max_retries: int = 3, base_delay: float = 1.0):
    """Call function with exponential backoff."""
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            
            delay = base_delay * (2 ** attempt) * (0.5 + random.random())
            print(f"  Attempt {attempt + 1} failed: {e}. Retrying in {delay:.1f}s...")
            time.sleep(min(delay, 0.1))  # Short for demo
    
    raise Exception("All retries failed")


# Demo
fail_count = [0]
def flaky_call():
    fail_count[0] += 1
    if fail_count[0] < 2:
        raise Exception("Rate limit")
    return "Success!"

try:
    result = call_with_retry(flaky_call)
    print(f"  Result: {result}")
except Exception as e:
    print(f"  Failed: {e}")


# =============================================================================
# SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("✅ LLMs COMPLETE!")
print("=" * 70)
print("""
COVERED:
✓ LLM Fundamentals (tokens, context, temperature)
✓ OpenAI API Usage
✓ Conversation Management
✓ Streaming Responses
✓ Function/Tool Calling
✓ Structured Output
✓ Embeddings
✓ Error Handling & Best Practices
""")
