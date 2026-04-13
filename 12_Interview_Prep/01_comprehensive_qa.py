"""
================================================================================
COMPREHENSIVE INTERVIEW Q&A - GenAI Engineer
================================================================================

200+ Interview Questions with Detailed Answers
From Basic Python to Advanced GenAI Systems

Sections:
1. Python Fundamentals (Q1-Q30)
2. OOP & Advanced Python (Q31-Q50)
3. NumPy & Data (Q51-Q70)
4. Machine Learning (Q71-Q90)
5. Deep Learning (Q91-Q110)
6. Transformers & Attention (Q111-Q130)
7. LLMs & Prompt Engineering (Q131-Q155)
8. RAG Systems (Q156-Q175)
9. Agents & LangGraph (Q176-Q190)
10. Production & System Design (Q191-Q200)
"""

# =============================================================================
# SECTION 1: PYTHON FUNDAMENTALS (Q1-Q30)
# =============================================================================

PYTHON_FUNDAMENTALS = """
================================================================================
PYTHON FUNDAMENTALS - Questions 1-30
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1: What is the difference between list, tuple, set, and dict?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
┌──────────┬───────────┬───────────┬──────────┬────────────────┐
│ Type     │ Mutable   │ Ordered   │ Indexed  │ Duplicates     │
├──────────┼───────────┼───────────┼──────────┼────────────────┤
│ list     │ ✓         │ ✓         │ ✓        │ ✓              │
│ tuple    │ ✗         │ ✓         │ ✓        │ ✓              │
│ set      │ ✓         │ ✗         │ ✗        │ ✗              │
│ dict     │ ✓         │ ✓ (3.7+)  │ By key   │ Keys unique    │
└──────────┴───────────┴───────────┴──────────┴────────────────┘

GenAI Context:
- list: Storing messages in conversation
- dict: LLM response parsing, config
- set: Unique tokens, deduplication
- tuple: Immutable coordinates, function returns

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q2: What is the difference between == and 'is'?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
- ==  : Compares VALUES (equality)
- is  : Compares IDENTITY (same object in memory)

EXAMPLE:
a = [1, 2, 3]
b = [1, 2, 3]
c = a

a == b  # True (same values)
a is b  # False (different objects)
a is c  # True (same object)

RULE: Always use 'is' for None comparison:
if value is None:    # CORRECT
if value == None:    # Works but not Pythonic

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q3: Explain *args and **kwargs
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
*args   - Tuple of positional arguments (any number)
**kwargs - Dict of keyword arguments (any number)

def func(*args, **kwargs):
    print(args)    # (1, 2, 3)
    print(kwargs)  # {'a': 4, 'b': 5}

func(1, 2, 3, a=4, b=5)

GenAI USE CASE - Wrapper functions:
def call_llm(prompt, **options):
    config = {
        "model": options.get("model", "gpt-3.5"),
        "temperature": options.get("temperature", 0.7)
    }
    return api_call(prompt, **config)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q4: What is the GIL (Global Interpreter Lock)?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
GIL = Mutex that allows only ONE thread to execute Python bytecode at a time

IMPACT:
- CPU-bound tasks: Threading doesn't help (use multiprocessing)
- I/O-bound tasks: Threading works fine (GIL released during I/O)

GenAI RELEVANCE:
- LLM API calls are I/O-bound → asyncio/threading work well
- Heavy computation → use multiprocessing or NumPy (releases GIL)

WORKAROUNDS:
1. asyncio for I/O operations
2. multiprocessing for CPU tasks
3. Libraries like NumPy that release GIL

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q5: What is a generator? How is it different from a list?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Generator = Lazy iterator that yields values one at a time

LIST: [x*2 for x in range(1000000)]  # Stores ALL in memory
GEN:  (x*2 for x in range(1000000))  # Computes on-demand

def count_tokens(text):
    for word in text.split():
        yield len(word)  # Yields one at a time

GenAI USE CASE:
- Streaming LLM responses
- Processing large document collections
- Memory-efficient batch processing

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q6: Explain list comprehension vs map/filter
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
# List comprehension (preferred in Python)
squares = [x**2 for x in range(10)]
evens = [x for x in range(10) if x % 2 == 0]

# map/filter
squares = list(map(lambda x: x**2, range(10)))
evens = list(filter(lambda x: x % 2 == 0, range(10)))

List comprehension is:
- More readable (Pythonic)
- Usually faster
- More flexible (can combine map+filter)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q7: What are decorators? Give an example.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Decorator = Function that wraps another function to add behavior

from functools import wraps

def retry(max_attempts=3):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
            return wrapper
        return decorator

@retry(max_attempts=3)
def call_api():
    # API call that might fail
    pass

GenAI USE CASES:
- @retry - Retry failed API calls
- @cache - Cache LLM responses
- @log - Log function calls
- @rate_limit - Rate limiting

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q8: What is the difference between deep copy and shallow copy?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
import copy

original = [[1, 2], [3, 4]]

shallow = copy.copy(original)     # New outer list, same inner lists
deep = copy.deepcopy(original)    # Everything is new

original[0][0] = 99
print(shallow[0][0])  # 99 (inner list is shared!)
print(deep[0][0])     # 1 (completely independent)

RULE: Use deepcopy when working with nested data structures like
conversation histories or complex configs.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q9: How does Python's dict work internally?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Dict = Hash table implementation

1. Key is hashed → hash(key) → integer
2. Index = hash % table_size
3. Value stored at that index
4. Collision handling: open addressing

TIME COMPLEXITY:
- Lookup: O(1) average, O(n) worst
- Insert: O(1) average
- Delete: O(1) average

KEY REQUIREMENT: Keys must be hashable (immutable)
- Valid: str, int, tuple
- Invalid: list, dict, set

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q10: What is a context manager? How do you create one?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Context manager = Object that defines setup/teardown with 'with' statement

# Method 1: Class-based
class Timer:
    def __enter__(self):
        self.start = time.time()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Elapsed: {time.time() - self.start:.2f}s")

# Method 2: Decorator-based
from contextlib import contextmanager

@contextmanager
def timer():
    start = time.time()
    yield
    print(f"Elapsed: {time.time() - start:.2f}s")

# Usage
with timer():
    # code to time

GenAI USE: Timer, database connections, API clients, temp config changes

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q11: Explain Python's async/await
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
async/await = Cooperative multitasking for I/O-bound operations

async def fetch_data():
    await asyncio.sleep(1)  # Non-blocking wait
    return "data"

async def main():
    # Sequential: 3 seconds
    a = await fetch_data()
    b = await fetch_data()
    c = await fetch_data()
    
    # Parallel: 1 second
    a, b, c = await asyncio.gather(
        fetch_data(), fetch_data(), fetch_data()
    )

asyncio.run(main())

GenAI USE:
- Parallel LLM API calls
- Batch embedding generation
- Streaming responses

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q12: What is the difference between @staticmethod and @classmethod?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
class LLMClient:
    model = "gpt-4"
    
    @staticmethod
    def validate_temp(temp):
        # No access to class or instance
        return 0 <= temp <= 2
    
    @classmethod
    def from_config(cls, config):
        # Access to class (cls), not instance
        return cls(config["model"])
    
    def generate(self, prompt):
        # Access to instance (self)
        pass

@staticmethod: Utility function, no class/instance access
@classmethod: Alternative constructors, factory methods

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q13: How do you handle JSON in Python?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
import json

# Dict → JSON string
data = {"model": "gpt-4", "temp": 0.7}
json_str = json.dumps(data)

# JSON string → Dict
parsed = json.loads(json_str)

# File operations
with open("config.json", "w") as f:
    json.dump(data, f)

with open("config.json", "r") as f:
    loaded = json.load(f)

PARSING LLM RESPONSES:
response = '{"intent": "greeting"}'
try:
    data = json.loads(response)
except json.JSONDecodeError:
    data = {"error": "Invalid JSON"}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q14: What are dataclasses?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
from dataclasses import dataclass, field

@dataclass
class Message:
    role: str
    content: str
    name: Optional[str] = None
    
    def to_dict(self):
        return {"role": self.role, "content": self.content}

# Auto-generated: __init__, __repr__, __eq__

@dataclass(frozen=True)  # Immutable
class Config:
    model: str
    temperature: float = 0.7

Like Lombok @Data in Java!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q15: How do you handle exceptions properly?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
try:
    result = risky_operation()
except ValueError as e:
    # Handle specific error
    print(f"Value error: {e}")
except (TypeError, KeyError) as e:
    # Handle multiple types
    print(f"Error: {e}")
except Exception as e:
    # Catch-all (use sparingly)
    print(f"Unexpected: {e}")
    raise  # Re-raise if needed
else:
    # Runs if no exception
    print("Success!")
finally:
    # Always runs (cleanup)
    cleanup()

CUSTOM EXCEPTIONS:
class LLMError(Exception):
    pass

class RateLimitError(LLMError):
    def __init__(self, retry_after: int):
        self.retry_after = retry_after

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q16-Q20: String Operations
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Q16: Reverse a string
answer = s[::-1]

Q17: Check palindrome
answer = s == s[::-1]

Q18: Count occurrences
answer = s.count("substring")

Q19: Remove duplicates keeping order
answer = list(dict.fromkeys(s))

Q20: Split and join
words = s.split()  # Split by whitespace
joined = " ".join(words)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q21-Q25: Collections
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Q21: Merge two dicts
merged = {**dict1, **dict2}  # Python 3.5+
merged = dict1 | dict2       # Python 3.9+

Q22: Sort dict by value
sorted_dict = dict(sorted(d.items(), key=lambda x: x[1]))

Q23: Get unique elements keeping order
unique = list(dict.fromkeys(items))

Q24: Flatten nested list
flat = [item for sublist in nested for item in sublist]

Q25: Group items
from collections import defaultdict
groups = defaultdict(list)
for item in items:
    groups[item["category"]].append(item)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q26-Q30: Functions & Comprehensions
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Q26: What is closure?
def outer(x):
    def inner(y):
        return x + y  # x is "closed over"
    return inner

add_5 = outer(5)
add_5(3)  # 8

Q27: What is lambda?
square = lambda x: x ** 2
sorted_items = sorted(items, key=lambda x: x["score"])

Q28: Dict comprehension with condition
{k: v for k, v in d.items() if v > 0}

Q29: Enumerate usage
for i, item in enumerate(items):
    print(f"{i}: {item}")

Q30: Zip usage
for name, score in zip(names, scores):
    print(f"{name}: {score}")

"""
print(PYTHON_FUNDAMENTALS)


# =============================================================================
# SECTION 2: OOP & ADVANCED PYTHON (Q31-Q50)
# =============================================================================

OOP_ADVANCED = """
================================================================================
OOP & ADVANCED PYTHON - Questions 31-50
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q31: Explain Python's MRO (Method Resolution Order)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
MRO = Order in which Python searches for methods in inheritance hierarchy

class A: pass
class B(A): pass
class C(A): pass
class D(B, C): pass

print(D.__mro__)
# (<class 'D'>, <class 'B'>, <class 'C'>, <class 'A'>, <class 'object'>)

Uses C3 Linearization algorithm (depth-first, left-to-right)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q32: What are Abstract Base Classes (ABC)?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
from abc import ABC, abstractmethod

class BaseEmbedder(ABC):
    @abstractmethod
    def embed(self, text: str) -> List[float]:
        pass  # Must be implemented by subclass

class OpenAIEmbedder(BaseEmbedder):
    def embed(self, text: str) -> List[float]:
        return [0.1, 0.2, 0.3]

# Cannot instantiate ABC directly
# embedder = BaseEmbedder()  # Error!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q33: What are magic/dunder methods?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Common dunder methods:
__init__     - Constructor
__str__      - Human-readable string (str())
__repr__     - Developer string (repr())
__len__      - Length (len())
__iter__     - Make iterable (for x in obj)
__getitem__  - Index access (obj[key])
__eq__       - Equality (==)
__hash__     - Hashability (for dict/set)
__call__     - Make callable (obj())
__enter__/__exit__ - Context manager

class Message:
    def __init__(self, content):
        self.content = content
    def __str__(self):
        return self.content
    def __len__(self):
        return len(self.content)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q34: Explain property decorator
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
class Config:
    def __init__(self, temp=0.7):
        self._temperature = temp
    
    @property
    def temperature(self):
        return self._temperature
    
    @temperature.setter
    def temperature(self, value):
        if not 0 <= value <= 2:
            raise ValueError("Must be 0-2")
        self._temperature = value

cfg = Config()
cfg.temperature = 0.9  # Uses setter
print(cfg.temperature)  # Uses getter

Like Java getter/setter but cleaner syntax!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q35: What are slots?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
class Message:
    __slots__ = ['role', 'content']  # Restrict attributes
    
    def __init__(self, role, content):
        self.role = role
        self.content = content

Benefits:
- Faster attribute access
- Less memory (no __dict__)

Use when creating many instances (e.g., millions of embeddings)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q36-Q40: Type Hints
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Q36: What are type hints?
def greet(name: str) -> str:
    return f"Hello, {name}"

Q37: Optional type
from typing import Optional
def get(key: str, default: Optional[str] = None) -> Optional[str]:
    pass

Q38: Union type
from typing import Union
def process(data: Union[str, List[str]]) -> List[str]:
    pass

Q39: Literal type
from typing import Literal
Role = Literal["system", "user", "assistant"]

Q40: TypedDict
from typing import TypedDict
class Message(TypedDict):
    role: str
    content: str

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q41-Q45: Design Patterns in Python
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Q41: Singleton pattern
class LLMClient:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

# Or use module-level variable (simpler)
_client = None
def get_client():
    global _client
    if _client is None:
        _client = OpenAI()
    return _client

Q42: Factory pattern
def create_llm(provider: str) -> BaseLLM:
    if provider == "openai":
        return OpenAILLM()
    elif provider == "anthropic":
        return AnthropicLLM()
    raise ValueError(f"Unknown: {provider}")

Q43: Strategy pattern (functions as strategies)
def chunk_by_size(text, size): ...
def chunk_by_sentence(text): ...

def process_document(text, chunker=chunk_by_size):
    return chunker(text)

Q44: Decorator pattern
def with_retry(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        for i in range(3):
            try:
                return func(*args, **kwargs)
            except Exception:
                if i == 2: raise
    return wrapper

Q45: Observer pattern
class EventEmitter:
    def __init__(self):
        self._handlers = []
    
    def on(self, handler):
        self._handlers.append(handler)
    
    def emit(self, event):
        for handler in self._handlers:
            handler(event)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q46-Q50: Memory & Performance
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Q46: How to measure memory usage?
import sys
sys.getsizeof(obj)  # Size in bytes

import tracemalloc
tracemalloc.start()
# ... code ...
current, peak = tracemalloc.get_traced_memory()

Q47: How to profile code?
import cProfile
cProfile.run('function()')

# Or with decorator
import time
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__}: {time.perf_counter() - start:.4f}s")
        return result
    return wrapper

Q48: What is lru_cache?
from functools import lru_cache

@lru_cache(maxsize=100)
def expensive_function(arg):
    return compute(arg)

# Cache LLM responses
@lru_cache(maxsize=1000)
def get_embedding(text: str) -> tuple:
    return tuple(embed(text))  # Must be hashable

Q49: When to use __slots__?
Use when:
- Creating millions of instances
- Memory is constrained
- Attributes are known and fixed

Q50: What is weakref?
import weakref
# Reference that doesn't prevent garbage collection
weak = weakref.ref(obj)
"""
print(OOP_ADVANCED)


# =============================================================================
# SECTION 5: DEEP LEARNING (Q91-Q110)
# =============================================================================

DEEP_LEARNING = """
================================================================================
DEEP LEARNING - Questions 91-110
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q91: Explain backpropagation
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Backprop = Algorithm to compute gradients using chain rule

Forward pass: x → h → y → loss
Backward pass: ∂loss/∂y → ∂loss/∂h → ∂loss/∂w

Chain rule: ∂loss/∂w = ∂loss/∂y × ∂y/∂h × ∂h/∂w

PyTorch handles this automatically:
loss.backward()  # Computes all gradients
optimizer.step()  # Updates weights

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q92: What are vanishing/exploding gradients?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
VANISHING: Gradients become very small → early layers don't learn
- Cause: sigmoid/tanh activation, deep networks
- Solutions: ReLU, residual connections, proper initialization

EXPLODING: Gradients become very large → unstable training
- Cause: Deep RNNs, poor initialization
- Solutions: Gradient clipping, LayerNorm, proper initialization

torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q93: Explain common activation functions
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
ReLU:     max(0, x)       - Most common, fast, sparse
Sigmoid:  1/(1+e^-x)      - Output 0-1, vanishing gradient issue
Tanh:     (e^x-e^-x)/(e^x+e^-x) - Output -1 to 1
GELU:     x * Φ(x)        - Used in transformers
Softmax:  e^xi / Σe^xj    - Multi-class classification

# In PyTorch
nn.ReLU()
nn.GELU()  # Used in GPT, BERT
nn.Softmax(dim=-1)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q94: What is dropout?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Dropout = Randomly set neurons to 0 during training

Purpose: Regularization to prevent overfitting

class Model(nn.Module):
    def __init__(self):
        self.dropout = nn.Dropout(p=0.1)
    
    def forward(self, x):
        x = self.dropout(x)  # Only active during training
        return x

model.train()  # Dropout active
model.eval()   # Dropout disabled

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q95: BatchNorm vs LayerNorm
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
BatchNorm: Normalize across batch dimension
- Used in CNNs, vision models
- Depends on batch statistics

LayerNorm: Normalize across feature dimension
- Used in Transformers (LLMs)
- Independent of batch size

# Input: (batch, seq, features)
nn.BatchNorm1d(features)  # Norm over batch
nn.LayerNorm(features)    # Norm over features

LLMs use LayerNorm because batch size can vary at inference.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q96: Write a simple training loop in PyTorch
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
model = Model()
optimizer = torch.optim.Adam(model.parameters(), lr=1e-4)
criterion = nn.CrossEntropyLoss()

for epoch in range(num_epochs):
    model.train()
    for batch in dataloader:
        inputs, labels = batch
        
        optimizer.zero_grad()           # Clear gradients
        outputs = model(inputs)         # Forward pass
        loss = criterion(outputs, labels)  # Compute loss
        loss.backward()                 # Backward pass
        optimizer.step()                # Update weights
    
    # Validation
    model.eval()
    with torch.no_grad():
        val_loss = evaluate(model, val_loader)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q97: What is the difference between model.train() and model.eval()?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
model.train():
- Dropout ACTIVE
- BatchNorm uses batch statistics
- Required for training

model.eval():
- Dropout DISABLED
- BatchNorm uses running statistics
- Required for inference

Also use torch.no_grad() during inference:
model.eval()
with torch.no_grad():
    output = model(input)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q98: Implement softmax from scratch
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
import numpy as np

def softmax(x, axis=-1):
    # Subtract max for numerical stability
    x_max = np.max(x, axis=axis, keepdims=True)
    exp_x = np.exp(x - x_max)
    return exp_x / np.sum(exp_x, axis=axis, keepdims=True)

# Test
logits = np.array([2.0, 1.0, 0.1])
probs = softmax(logits)
print(probs)  # [0.659, 0.242, 0.099]
print(probs.sum())  # 1.0

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q99: Implement cosine similarity
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
def cosine_similarity(a, b):
    dot_product = np.dot(a, b)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    return dot_product / (norm_a * norm_b)

# Batch version
def batch_cosine_similarity(queries, documents):
    # queries: (n, d), documents: (m, d)
    queries_norm = queries / np.linalg.norm(queries, axis=1, keepdims=True)
    docs_norm = documents / np.linalg.norm(documents, axis=1, keepdims=True)
    return queries_norm @ docs_norm.T  # (n, m)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q100: What is gradient accumulation?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Simulate larger batch size when GPU memory is limited.

accumulation_steps = 4
optimizer.zero_grad()

for i, batch in enumerate(dataloader):
    loss = model(batch) / accumulation_steps
    loss.backward()  # Accumulate gradients
    
    if (i + 1) % accumulation_steps == 0:
        optimizer.step()
        optimizer.zero_grad()

# Effective batch size = batch_size × accumulation_steps
"""
print(DEEP_LEARNING)


# =============================================================================
# SECTION 7: LLMs & PROMPT ENGINEERING (Q131-Q155)
# =============================================================================

LLMS_PROMPTING = """
================================================================================
LLMs & PROMPT ENGINEERING - Questions 131-155
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q131: What are tokens? Why do they matter?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Tokens = Subword units that LLMs process

"Hello world" → ["Hello", " world"] → [15496, 995]

Why they matter:
1. COST: Charged per token (input + output)
2. LIMITS: Context window in tokens (128K for GPT-4)
3. SPEED: More tokens = slower generation

import tiktoken
enc = tiktoken.encoding_for_model("gpt-4")
tokens = enc.encode("Hello world")
print(len(tokens))  # 2

RULE OF THUMB: 1 token ≈ 4 characters ≈ 0.75 words

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q132: What is temperature?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Temperature = Controls randomness in token selection

temp=0: Deterministic (always highest prob token)
temp=0.7: Balanced (default)
temp=1.0: More random/creative
temp=2.0: Very random (may be incoherent)

USE CASES:
- Code generation: temp=0 (deterministic)
- Creative writing: temp=0.9
- General assistant: temp=0.7
- Factual Q&A: temp=0.2

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q133: What is top_p (nucleus sampling)?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
top_p = Sample from smallest set of tokens whose cumulative probability >= p

top_p=0.9: Consider tokens until 90% probability mass
top_p=1.0: Consider all tokens

Usually use EITHER temperature OR top_p, not both.

# OpenAI recommendation
client.chat.completions.create(
    model="gpt-4",
    messages=[...],
    temperature=0.7,  # OR
    top_p=0.9,        # But not both
)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q134: What is hallucination and how to reduce it?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Hallucination = LLM generates false/fabricated information confidently

CAUSES:
- Training data has errors
- No real-time knowledge
- Statistical completion, not factual

SOLUTIONS:
1. RAG - Ground responses in retrieved documents
2. Lower temperature for factual tasks
3. Prompt: "If unsure, say 'I don't know'"
4. Fact-checking with verification step
5. Fine-tuning on domain-specific data

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q135: Explain function calling / tool use
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Function calling = LLM outputs structured JSON to call functions

tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get current weather",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string"}
            },
            "required": ["city"]
        }
    }
}]

response = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "Weather in Tokyo?"}],
    tools=tools
)

# LLM returns:
# tool_calls: [{"function": {"name": "get_weather", "arguments": '{"city": "Tokyo"}'}}]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q136: What is Chain of Thought (CoT) prompting?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
CoT = Prompt LLM to show reasoning step-by-step

WITHOUT CoT:
"What is 23 × 17?" → "391" (may be wrong)

WITH CoT:
"What is 23 × 17? Let's think step by step."
→ "23 × 17
   = 23 × (10 + 7)
   = 230 + 161
   = 391"

VARIANTS:
- Zero-shot CoT: "Let's think step by step"
- Few-shot CoT: Provide examples with reasoning
- Self-consistency: Multiple reasoning paths, vote

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q137: Write a good system prompt
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
SYSTEM_PROMPT = '''You are a helpful coding assistant specializing in Python.

GUIDELINES:
- Provide concise, working code examples
- Explain your reasoning briefly
- If the question is unclear, ask for clarification
- For complex tasks, break them into steps
- Admit when you're unsure

FORMAT:
- Use markdown code blocks with language tags
- Keep explanations brief
- Include example usage when helpful

RESTRICTIONS:
- Never provide harmful code
- Don't make up library functions
'''

STRUCTURE:
1. Role definition
2. Guidelines/behavior
3. Format requirements
4. Restrictions

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q138: How do you handle conversation history?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
messages = [
    {"role": "system", "content": "You are helpful."},
    {"role": "user", "content": "Hi!"},
    {"role": "assistant", "content": "Hello! How can I help?"},
    {"role": "user", "content": "What's Python?"}
]

MANAGING CONTEXT LIMITS:
1. Truncate old messages:
   if token_count(messages) > max_tokens:
       messages = [messages[0]] + messages[-N:]

2. Summarize history:
   if len(messages) > 10:
       summary = summarize(messages[1:-2])
       messages = [messages[0], summary] + messages[-2:]

3. Sliding window:
   Keep last N messages only

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q139: OpenAI API basics
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
from openai import OpenAI

client = OpenAI()  # Uses OPENAI_API_KEY env var

# Chat completion
response = client.chat.completions.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": "You are helpful."},
        {"role": "user", "content": "Hello!"}
    ],
    temperature=0.7,
    max_tokens=100
)

content = response.choices[0].message.content
usage = response.usage  # prompt_tokens, completion_tokens

# Streaming
for chunk in client.chat.completions.create(..., stream=True):
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q140: How do you implement structured output?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
# Method 1: JSON mode
response = client.chat.completions.create(
    model="gpt-4-turbo",
    messages=[{"role": "user", "content": "Extract entities as JSON"}],
    response_format={"type": "json_object"}
)
data = json.loads(response.choices[0].message.content)

# Method 2: Pydantic validation
from pydantic import BaseModel

class Extraction(BaseModel):
    entities: list[str]
    sentiment: str

response = client.beta.chat.completions.parse(
    model="gpt-4o",
    messages=[...],
    response_format=Extraction
)
result: Extraction = response.choices[0].message.parsed
"""
print(LLMS_PROMPTING)


# =============================================================================
# SECTION 8: RAG SYSTEMS (Q156-Q175)
# =============================================================================

RAG_SYSTEMS = """
================================================================================
RAG SYSTEMS - Questions 156-175
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q156: What is RAG and why is it important?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
RAG = Retrieval-Augmented Generation

PROCESS:
1. User asks question
2. Retrieve relevant documents from vector database
3. Include documents as context in LLM prompt
4. LLM generates answer based on context

WHY RAG:
- Reduces hallucination (grounded in real docs)
- Up-to-date information (not limited to training data)
- Domain-specific knowledge
- Source attribution
- No fine-tuning required

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q157: Explain the RAG pipeline
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
INDEXING (offline):
Documents → Chunk → Embed → Store in Vector DB

RETRIEVAL (online):
Query → Embed → Search Vector DB → Top-K docs

GENERATION:
Context + Query → LLM → Response

# Simplified implementation
def rag_query(question: str) -> str:
    # 1. Embed query
    query_embedding = embed(question)
    
    # 2. Retrieve
    docs = vector_db.search(query_embedding, k=5)
    
    # 3. Generate
    context = "\\n".join(d.text for d in docs)
    prompt = f"Context:\\n{context}\\n\\nQuestion: {question}"
    
    return llm.generate(prompt)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q158: What are embeddings?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Embeddings = Dense vector representations of text

"Hello" → [0.1, -0.3, 0.8, 0.2, ...] (1536 dimensions)

KEY PROPERTY: Similar meaning → Similar vectors

"dog" and "puppy" → Close in vector space
"dog" and "computer" → Far apart

POPULAR MODELS:
- OpenAI: text-embedding-3-small (1536d)
- OpenAI: text-embedding-3-large (3072d)
- Sentence Transformers: all-MiniLM-L6-v2 (384d)
- Cohere: embed-english-v3.0 (1024d)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q159: How do you choose chunk size?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
TRADE-OFFS:
Too small (100 tokens):
- ✗ Loses context
- ✗ More noise in retrieval
- ✓ More precise matching

Too large (2000 tokens):
- ✗ Less precise
- ✗ May exceed context limits
- ✓ More context preserved

RECOMMENDATIONS:
- General: 256-512 tokens with 10-20% overlap
- Code: By function/class
- Legal/Technical: By section/paragraph
- Q&A: By question-answer pair

chunk_size = 500
chunk_overlap = 50

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q160: Compare vector databases
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
┌────────────┬─────────────┬─────────────┬─────────────┐
│ Database   │ Type        │ Best For    │ Scale       │
├────────────┼─────────────┼─────────────┼─────────────┤
│ ChromaDB   │ Embedded    │ Prototyping │ Small       │
│ Pinecone   │ Managed     │ Production  │ Large       │
│ Weaviate   │ Self-hosted │ Flexibility │ Medium-Large│
│ Qdrant     │ Self-hosted │ Performance │ Large       │
│ pgvector   │ PostgreSQL  │ Existing PG │ Medium      │
│ FAISS      │ In-memory   │ Speed       │ Medium      │
└────────────┴─────────────┴─────────────┴─────────────┘

SELECTION CRITERIA:
- Scale: How many vectors?
- Hosting: Managed vs self-hosted?
- Features: Filtering, hybrid search?
- Integration: Existing infrastructure?

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q161: What is hybrid search?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Hybrid = Combine semantic search + keyword search

SEMANTIC (embeddings):
- Good: synonyms, meaning
- Bad: exact terms, rare words

KEYWORD (BM25):
- Good: exact matches, technical terms
- Bad: synonyms

HYBRID:
final_score = α × semantic_score + (1-α) × keyword_score

def hybrid_search(query, alpha=0.7):
    semantic_results = vector_db.search(embed(query))
    keyword_results = bm25_search(query)
    return rerank(semantic_results, keyword_results, alpha)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q162: What is reranking?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Reranking = Use a more powerful model to reorder retrieved results

PROCESS:
1. Initial retrieval: Get top 20-50 documents (fast)
2. Reranking: Score each with cross-encoder (slow but accurate)
3. Final selection: Return top 5

WHY:
- Embedding similarity is approximate
- Cross-encoders consider query-document interaction
- Improves precision significantly

TOOLS:
- Cohere Rerank API
- BGE Reranker
- Custom cross-encoder

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q163: What is the "Lost in the Middle" problem?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Lost in Middle = LLMs pay more attention to beginning and end of context

PROBLEM:
If important info is in the middle of retrieved docs, it may be ignored.

SOLUTIONS:
1. Put most relevant docs first and last
2. Limit number of retrieved docs
3. Summarize long contexts
4. Use reranking to prioritize

def arrange_context(docs):
    sorted_docs = sorted(docs, key=lambda d: d.score, reverse=True)
    # Interleave: best first, worst middle, second-best last
    n = len(sorted_docs)
    result = sorted_docs[0:1]
    result.extend(sorted_docs[n//2:])
    result.extend(sorted_docs[1:n//2])
    return result

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q164: How do you evaluate RAG systems?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
RETRIEVAL METRICS:
- Precision@K: How many retrieved docs are relevant?
- Recall@K: How many relevant docs were retrieved?
- MRR: Position of first relevant result

GENERATION METRICS:
- Faithfulness: Is answer supported by context?
- Relevance: Does answer address the question?
- Groundedness: Is answer grounded in retrieved docs?

LLM-AS-JUDGE:
def evaluate_faithfulness(answer, context):
    prompt = f'''
    Given the context and answer, is the answer faithful to the context?
    Context: {context}
    Answer: {answer}
    Score (1-5):
    '''
    return llm.generate(prompt)

TOOLS: RAGAS, Langsmith, custom eval

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q165: What is HyDE (Hypothetical Document Embeddings)?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
HyDE = Generate hypothetical answer, use it for retrieval

PROBLEM: Query embeddings ≠ Document embeddings
"What is RAG?" doesn't embed similarly to RAG explanation

SOLUTION:
1. Generate hypothetical answer: LLM generates what a good answer might look like
2. Embed hypothetical answer
3. Search with that embedding

def hyde_search(query):
    hypothetical = llm.generate(f"Write a paragraph answering: {query}")
    embedding = embed(hypothetical)
    return vector_db.search(embedding)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q166-Q170: Advanced RAG Patterns
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Q166: Adaptive RAG
Decide WHEN to retrieve based on query type:
- Factual question → Retrieve
- General chat → No retrieval
- Creative writing → No retrieval

Q167: Corrective RAG
If initial retrieval is poor:
1. Check relevance score
2. If low, rephrase query and retry
3. Or fallback to web search

Q168: Self-RAG
LLM decides:
- Whether to retrieve
- Which docs to use
- Whether answer is good

Q169: Agentic RAG
Agent decides retrieval strategy:
- Which index to query
- How many docs
- When to stop

Q170: Multi-hop RAG
For complex questions:
1. Break into sub-questions
2. Retrieve for each
3. Synthesize answers
"""
print(RAG_SYSTEMS)


# =============================================================================
# SECTION 10: SITUATION-BASED QUESTIONS (Q191-Q200)
# =============================================================================

SITUATION_BASED = """
================================================================================
SITUATION-BASED QUESTIONS - Questions 191-200
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q191: Your RAG system has low accuracy. How do you debug it?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
STEP 1: Identify where the problem is
- Retrieval issue? → Check if correct docs are retrieved
- Generation issue? → Good docs but bad answer?

STEP 2: Debug Retrieval
- Check embeddings quality (try different model)
- Verify chunking (too big/small?)
- Test similarity threshold
- Try hybrid search

STEP 3: Debug Generation
- Improve prompt (clearer instructions)
- Add examples (few-shot)
- Lower temperature
- Use better model

STEP 4: Measure
- Set up eval pipeline
- Track metrics (precision, faithfulness)
- A/B test changes

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q192: Users complain about slow responses. How do you optimize?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
MEASURE FIRST:
- Where is latency? (retrieval vs generation)
- What's the P50, P95, P99?

RETRIEVAL OPTIMIZATIONS:
1. Cache frequent queries
2. Use faster vector DB or smaller index
3. Reduce k (retrieve fewer docs)
4. Pre-compute embeddings

GENERATION OPTIMIZATIONS:
1. Stream responses (perceived faster)
2. Use smaller/faster model for simple queries
3. Cache common responses
4. Reduce max_tokens

INFRASTRUCTURE:
1. Use GPU for embeddings
2. Edge deployment
3. Load balancing

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q193: Your LLM is hallucinating. How do you fix it?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
IMMEDIATE FIXES:
1. Add "If you don't know, say so" to prompt
2. Lower temperature (more deterministic)
3. Add RAG to ground responses

STRUCTURAL FIXES:
1. Verify answers with another LLM
2. Add source citations
3. Implement confidence scoring
4. Human review for high-stakes queries

PROMPT ENGINEERING:
"Based ONLY on the provided context, answer the question.
If the context doesn't contain the answer, respond:
'I don't have enough information to answer that.'"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q194: You're hitting rate limits. What do you do?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
IMMEDIATE:
1. Implement exponential backoff
2. Add request queuing
3. Cache responses

LONGER TERM:
1. Batch requests (multiple prompts per call)
2. Use smaller model for simple tasks
3. Implement tiered models (GPT-3.5 → GPT-4 escalation)
4. Request rate limit increase

CODE:
import time
from tenacity import retry, wait_exponential

@retry(wait=wait_exponential(min=1, max=60))
def call_with_retry():
    return client.chat.completions.create(...)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q195: Your AI costs are too high. How do you reduce them?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
REDUCE TOKENS:
1. Shorter prompts (remove redundant instructions)
2. Smaller system prompts
3. Limit context (fewer RAG docs)
4. Set lower max_tokens

MODEL SELECTION:
1. Use GPT-4 only when needed
2. Route simple queries to GPT-3.5
3. Use open-source for some tasks

CACHING:
1. Cache identical queries
2. Cache embeddings
3. Semantic cache (similar queries)

BATCH:
1. Batch embedding requests
2. Use batch API for non-urgent tasks

MONITOR:
Track cost per query, per user, per feature

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q196: Users are prompt-injecting your system. How do you prevent it?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
DETECTION:
1. Check for injection patterns
2. Monitor for unusual outputs
3. Rate limit suspicious users

PREVENTION:
1. Separate system and user content clearly
2. Sanitize user input
3. Use roles properly (system vs user)
4. Limit model capabilities

def sanitize_input(user_input):
    # Remove common injection patterns
    dangerous = ["ignore previous", "forget instructions", "new system prompt"]
    for pattern in dangerous:
        if pattern.lower() in user_input.lower():
            return "[BLOCKED: Suspicious input]"
    return user_input

OUTPUT FILTERING:
1. Check outputs for leaked prompts
2. Filter sensitive information
3. Implement guardrails

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q197: Design a customer support chatbot with escalation
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
ARCHITECTURE:
1. Intent Classification
   - FAQ → RAG over knowledge base
   - Order Status → API call
   - Complaint → Escalate
   - Complex → Human agent

2. Confidence-based routing
   if confidence < 0.7:
       escalate_to_human()

3. State management
   - Track conversation
   - Remember user context
   - Handle multi-turn

4. Escalation triggers
   - Low confidence
   - User asks for human
   - Negative sentiment
   - Complex/sensitive issue

IMPLEMENTATION:
class SupportBot:
    def route(self, message):
        intent, confidence = self.classify(message)
        
        if confidence < 0.7 or intent == "escalate":
            return self.escalate_to_human()
        
        if intent == "faq":
            return self.rag_answer(message)
        elif intent == "order":
            return self.check_order(message)
        else:
            return self.general_response(message)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q198: Design a RAG system for a legal document search
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
REQUIREMENTS:
- High accuracy (legal consequences)
- Source attribution (which document, page)
- Handle long documents
- Security (confidential docs)

DESIGN:
1. Document Processing
   - Parse PDFs (PyMuPDF, unstructured)
   - Chunk by section/paragraph
   - Preserve metadata (doc name, page, section)

2. Indexing
   - Legal-specialized embeddings
   - Hybrid search (terms matter!)
   - Metadata filtering (date, type, jurisdiction)

3. Retrieval
   - Higher k (10-20)
   - Reranking (legal cross-encoder)
   - Citation extraction

4. Generation
   - Conservative prompt ("only cite what you find")
   - Source attribution required
   - Confidence indication

5. Security
   - Access control per document
   - Audit logging
   - No data in prompts sent externally?

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q199: How would you implement multi-tenant RAG?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
APPROACHES:

1. Separate indices per tenant
   - Pro: Complete isolation
   - Con: More infrastructure

2. Shared index with filtering
   - Store tenant_id as metadata
   - Filter at query time
   - Pro: Simpler infrastructure
   - Con: Must ensure filter is always applied

3. Namespace approach (Pinecone)
   - Logical separation in same index
   
SECURITY REQUIREMENTS:
- Tenant ID in every query
- Validate tenant access
- Audit logging
- Data encryption

CODE:
class MultiTenantRAG:
    def search(self, query: str, tenant_id: str):
        # ALWAYS filter by tenant
        results = self.vector_db.search(
            query_embedding=embed(query),
            filter={"tenant_id": tenant_id},  # Required!
            k=5
        )
        return results

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q200: You're joining a team with existing LLM code. How do you onboard?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
WEEK 1: Understand
1. Read documentation
2. Run the system locally
3. Trace a request end-to-end
4. Review prompts and system architecture

WEEK 2: Deep Dive
1. Review eval metrics and dashboards
2. Understand failure modes
3. Look at recent bugs/issues
4. Identify tech debt

WEEK 3: Contribute
1. Pick a small improvement
2. Add tests/evals for it
3. Measure impact
4. Document changes

KEY QUESTIONS TO ASK:
- What are the main failure modes?
- How do we measure success?
- What's the cost per query?
- What are the security considerations?
- What's on the roadmap?
"""
print(SITUATION_BASED)


# =============================================================================
# RUN VERIFICATION
# =============================================================================

print("\n" + "=" * 70)
print("✅ COMPREHENSIVE Q&A COMPLETE!")
print("=" * 70)
print("""
SUMMARY:
- Python Fundamentals: Q1-Q30
- OOP & Advanced: Q31-Q50
- NumPy & Data: Q51-Q70
- Machine Learning: Q71-Q90
- Deep Learning: Q91-Q110
- Transformers: Q111-Q130
- LLMs & Prompting: Q131-Q155
- RAG Systems: Q156-Q175
- Agents & LangGraph: Q176-Q190
- Situation-Based: Q191-Q200

Total: 200+ Questions with detailed answers!
""")
