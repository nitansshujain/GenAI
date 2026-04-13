"""
================================================================================
PYTHON FUNDAMENTALS - Complete Guide for GenAI Engineers
================================================================================

This module covers ALL Python basics needed for GenAI/ML roles.
From Java developer perspective where applicable.

Topics:
1. Variables & Data Types
2. Strings & String Operations
3. Collections (List, Dict, Set, Tuple)
4. Control Flow (if/elif/else, loops)
5. Functions & Lambda
6. Comprehensions
7. Error Handling
"""

# =============================================================================
# SECTION 1: VARIABLES & DATA TYPES
# =============================================================================

print("=" * 70)
print("SECTION 1: VARIABLES & DATA TYPES")
print("=" * 70)

# Python is dynamically typed (unlike Java's static typing)
name = "GPT-4"           # str
version = 4.0            # float
tokens = 128000          # int
is_available = True      # bool
config = None            # NoneType

print(f"Model: {name}, Version: {version}, Tokens: {tokens}")
print(f"Types: {type(name).__name__}, {type(version).__name__}, {type(tokens).__name__}")

# Type conversion
str_num = "42"
int_num = int(str_num)       # String to int
float_num = float(str_num)   # String to float
back_to_str = str(int_num)   # Int to string

print(f"\nType conversion: '{str_num}' -> {int_num} -> {float_num} -> '{back_to_str}'")

# Multiple assignment (Python-specific, not in Java)
a, b, c = 1, 2, 3
x = y = z = 0
print(f"Multiple assignment: a={a}, b={b}, c={c}, x=y=z={x}")

# Swapping (no temp variable needed!)
a, b = b, a
print(f"After swap: a={a}, b={b}")


# =============================================================================
# SECTION 2: STRINGS
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 2: STRINGS")
print("=" * 70)

# String creation
single = 'Hello'
double = "World"
multi = """This is a
multi-line string"""

# f-strings (Python 3.6+) - like String.format() in Java
model = "GPT-4"
temp = 0.7
prompt = f"Using {model} with temperature {temp}"
print(prompt)

# String methods (similar to Java String methods)
text = "  Hello World  "
print(f"Original: '{text}'")
print(f"strip(): '{text.strip()}'")
print(f"lower(): '{text.lower()}'")
print(f"upper(): '{text.upper()}'")
print(f"replace(): '{text.replace('World', 'AI')}'")
print(f"split(): {text.split()}")

# String slicing (Python-specific, powerful!)
s = "Hello World"
print(f"\nString: '{s}'")
print(f"s[0:5] = '{s[0:5]}'")      # First 5 chars
print(f"s[-5:] = '{s[-5:]}'")      # Last 5 chars
print(f"s[::2] = '{s[::2]}'")      # Every 2nd char
print(f"s[::-1] = '{s[::-1]}'")    # Reverse string

# String formatting for LLM prompts
template = """
System: You are a helpful assistant.
User: {question}
Assistant: Let me help you with that.
""".strip()

formatted = template.format(question="What is RAG?")
print(f"\nFormatted prompt:\n{formatted}")


# =============================================================================
# SECTION 3: COLLECTIONS
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 3: COLLECTIONS")
print("=" * 70)

# -----------------------------------------------------------------------------
# LIST (like ArrayList in Java) - Mutable, Ordered, Allows Duplicates
# -----------------------------------------------------------------------------
print("\n--- LIST ---")
models = ["gpt-4", "gpt-3.5", "claude"]
print(f"List: {models}")

# Operations
models.append("gemini")              # Add to end
models.insert(0, "gpt-4-turbo")      # Insert at index
removed = models.pop()               # Remove & return last
models.remove("gpt-3.5")             # Remove by value
print(f"After operations: {models}")

# Slicing
print(f"First 2: {models[:2]}")
print(f"Last 2: {models[-2:]}")

# List methods
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"\nNumbers: {numbers}")
print(f"sorted(): {sorted(numbers)}")      # Returns new list
print(f"len(): {len(numbers)}")
print(f"sum(): {sum(numbers)}")
print(f"max(): {max(numbers)}, min(): {min(numbers)}")
print(f"count(1): {numbers.count(1)}")

# -----------------------------------------------------------------------------
# DICTIONARY (like HashMap in Java) - Key-Value pairs
# -----------------------------------------------------------------------------
print("\n--- DICTIONARY ---")
config = {
    "model": "gpt-4",
    "temperature": 0.7,
    "max_tokens": 1000,
    "stream": True
}
print(f"Config: {config}")

# Access
print(f"Model: {config['model']}")
print(f"Safe get: {config.get('timeout', 30)}")  # Default if missing

# Modify
config["temperature"] = 0.9
config["top_p"] = 0.95
del config["stream"]
print(f"Modified: {config}")

# Iterate
print("\nIteration:")
for key, value in config.items():
    print(f"  {key}: {value}")

# Dictionary methods
print(f"Keys: {list(config.keys())}")
print(f"Values: {list(config.values())}")

# Nested dictionary (common in LLM responses)
response = {
    "choices": [
        {"message": {"role": "assistant", "content": "Hello!"}}
    ],
    "usage": {"prompt_tokens": 10, "completion_tokens": 5}
}
content = response["choices"][0]["message"]["content"]
print(f"\nNested access: {content}")

# -----------------------------------------------------------------------------
# SET (like HashSet in Java) - Unique values, Unordered
# -----------------------------------------------------------------------------
print("\n--- SET ---")
tags = {"python", "ml", "ai", "python"}  # Duplicate removed
print(f"Set (unique): {tags}")

# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
print(f"Union: {set1 | set2}")
print(f"Intersection: {set1 & set2}")
print(f"Difference: {set1 - set2}")

# Practical use: Remove duplicates from list
tokens = ["the", "cat", "sat", "on", "the", "mat"]
unique_tokens = list(set(tokens))
print(f"Unique tokens: {unique_tokens}")

# -----------------------------------------------------------------------------
# TUPLE (Immutable list) - Cannot change after creation
# -----------------------------------------------------------------------------
print("\n--- TUPLE ---")
point = (10, 20)
rgb = (255, 128, 0)
print(f"Point: {point}, RGB: {rgb}")

# Unpacking
x, y = point
r, g, b = rgb
print(f"Unpacked: x={x}, y={y}")

# Use as dict key (lists can't be dict keys!)
locations = {
    (0, 0): "origin",
    (1, 0): "east",
    (0, 1): "north"
}
print(f"Location at (0,0): {locations[(0, 0)]}")


# =============================================================================
# SECTION 4: CONTROL FLOW
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 4: CONTROL FLOW")
print("=" * 70)

# -----------------------------------------------------------------------------
# IF/ELIF/ELSE
# -----------------------------------------------------------------------------
print("\n--- IF/ELIF/ELSE ---")

def get_model_tier(model: str) -> str:
    """Determine model tier based on name."""
    if "gpt-4" in model:
        return "premium"
    elif "gpt-3.5" in model:
        return "standard"
    elif "claude" in model:
        return "premium"
    else:
        return "basic"

print(f"gpt-4: {get_model_tier('gpt-4')}")
print(f"gpt-3.5: {get_model_tier('gpt-3.5-turbo')}")

# Ternary operator (like Java's ? :)
is_streaming = True
mode = "streaming" if is_streaming else "batch"
print(f"Mode: {mode}")

# -----------------------------------------------------------------------------
# FOR LOOPS
# -----------------------------------------------------------------------------
print("\n--- FOR LOOPS ---")

# Iterate over list
models = ["gpt-4", "claude", "gemini"]
for model in models:
    print(f"  Model: {model}")

# With index (enumerate)
print("\nWith index:")
for i, model in enumerate(models):
    print(f"  {i}: {model}")

# Range
print("\nRange examples:")
for i in range(3):
    print(f"  i = {i}")

# Iterate over dict
config = {"model": "gpt-4", "temp": 0.7}
print("\nDict iteration:")
for key, value in config.items():
    print(f"  {key} = {value}")

# -----------------------------------------------------------------------------
# WHILE LOOPS
# -----------------------------------------------------------------------------
print("\n--- WHILE LOOP ---")

# Retry pattern (common in API calls)
max_retries = 3
attempt = 0
success = False

while attempt < max_retries and not success:
    attempt += 1
    print(f"  Attempt {attempt}...")
    if attempt == 2:  # Simulate success on 2nd try
        success = True
        print("  Success!")

# -----------------------------------------------------------------------------
# BREAK, CONTINUE, ELSE
# -----------------------------------------------------------------------------
print("\n--- BREAK/CONTINUE ---")

# Break: exit loop early
for i in range(10):
    if i == 5:
        break
    print(f"  {i}", end=" ")
print("(stopped at 5)")

# Continue: skip iteration
print("Even numbers:", end=" ")
for i in range(10):
    if i % 2 != 0:
        continue
    print(i, end=" ")
print()


# =============================================================================
# SECTION 5: FUNCTIONS
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 5: FUNCTIONS")
print("=" * 70)

# -----------------------------------------------------------------------------
# BASIC FUNCTIONS
# -----------------------------------------------------------------------------
print("\n--- BASIC FUNCTIONS ---")

def greet(name: str) -> str:
    """Simple function with type hints."""
    return f"Hello, {name}!"

print(greet("GenAI Engineer"))

# Default parameters
def create_prompt(question: str, system: str = "You are a helpful assistant") -> str:
    """Function with default parameter."""
    return f"System: {system}\nUser: {question}"

print(create_prompt("What is RAG?"))

# -----------------------------------------------------------------------------
# *args AND **kwargs (VERY IMPORTANT!)
# -----------------------------------------------------------------------------
print("\n--- *args and **kwargs ---")

def print_args(*args):
    """Accept any number of positional arguments."""
    print(f"  args = {args}")
    for arg in args:
        print(f"    - {arg}")

print_args("gpt-4", "claude", "gemini")

def print_kwargs(**kwargs):
    """Accept any number of keyword arguments."""
    print(f"  kwargs = {kwargs}")
    for key, value in kwargs.items():
        print(f"    {key} = {value}")

print_kwargs(model="gpt-4", temperature=0.7)

def combined(*args, **kwargs):
    """Both together - common in wrapper functions."""
    print(f"  args: {args}, kwargs: {kwargs}")

combined("a", "b", x=1, y=2)

# Real-world example: API call wrapper
def call_llm(prompt: str, **options) -> str:
    """Wrapper function using **kwargs."""
    config = {
        "model": options.get("model", "gpt-3.5-turbo"),
        "temperature": options.get("temperature", 0.7),
        "max_tokens": options.get("max_tokens", 100)
    }
    print(f"  Calling with: {config}")
    return f"Response to: {prompt[:20]}..."

result = call_llm("What is AI?", model="gpt-4", temperature=0.9)
print(f"  Result: {result}")

# -----------------------------------------------------------------------------
# LAMBDA FUNCTIONS
# -----------------------------------------------------------------------------
print("\n--- LAMBDA FUNCTIONS ---")

# Simple lambda
square = lambda x: x ** 2
print(f"square(5) = {square(5)}")

# With map/filter
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Squared: {squared}")
print(f"Evens: {evens}")

# Sorting with lambda
models = [
    {"name": "gpt-4", "cost": 0.03},
    {"name": "gpt-3.5", "cost": 0.002},
    {"name": "claude", "cost": 0.01}
]
sorted_models = sorted(models, key=lambda x: x["cost"])
print(f"Sorted by cost: {[m['name'] for m in sorted_models]}")


# =============================================================================
# SECTION 6: COMPREHENSIONS
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 6: COMPREHENSIONS")
print("=" * 70)

# -----------------------------------------------------------------------------
# LIST COMPREHENSION
# -----------------------------------------------------------------------------
print("\n--- LIST COMPREHENSION ---")

# Basic
squares = [x**2 for x in range(5)]
print(f"Squares: {squares}")

# With condition
evens = [x for x in range(10) if x % 2 == 0]
print(f"Evens: {evens}")

# Transform and filter
words = ["HELLO", "World", "AI"]
lower_long = [w.lower() for w in words if len(w) > 2]
print(f"Lower long words: {lower_long}")

# Nested (flatten)
matrix = [[1, 2], [3, 4], [5, 6]]
flat = [x for row in matrix for x in row]
print(f"Flattened: {flat}")

# -----------------------------------------------------------------------------
# DICTIONARY COMPREHENSION
# -----------------------------------------------------------------------------
print("\n--- DICT COMPREHENSION ---")

# Basic
squares_dict = {x: x**2 for x in range(5)}
print(f"Squares dict: {squares_dict}")

# From two lists
keys = ["model", "temp", "tokens"]
values = ["gpt-4", 0.7, 100]
config = {k: v for k, v in zip(keys, values)}
print(f"Config: {config}")

# Filter dict
config = {"model": "gpt-4", "temp": 0.7, "debug": True}
filtered = {k: v for k, v in config.items() if k != "debug"}
print(f"Filtered: {filtered}")

# -----------------------------------------------------------------------------
# SET COMPREHENSION
# -----------------------------------------------------------------------------
print("\n--- SET COMPREHENSION ---")

words = ["hello", "HELLO", "Hello", "world"]
unique_lower = {w.lower() for w in words}
print(f"Unique lowercase: {unique_lower}")


# =============================================================================
# SECTION 7: ERROR HANDLING
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 7: ERROR HANDLING")
print("=" * 70)

# -----------------------------------------------------------------------------
# TRY/EXCEPT
# -----------------------------------------------------------------------------
print("\n--- TRY/EXCEPT ---")

def safe_divide(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except TypeError:
        return "Invalid types"

print(f"10/2 = {safe_divide(10, 2)}")
print(f"10/0 = {safe_divide(10, 0)}")

# -----------------------------------------------------------------------------
# TRY/EXCEPT/ELSE/FINALLY
# -----------------------------------------------------------------------------
print("\n--- TRY/EXCEPT/ELSE/FINALLY ---")

def process_data(data):
    try:
        result = int(data)
    except ValueError as e:
        print(f"  Error: {e}")
        result = None
    else:
        print(f"  Success! Converted to {result}")
    finally:
        print("  Cleanup done")
    return result

process_data("42")
process_data("not_a_number")

# -----------------------------------------------------------------------------
# RAISING EXCEPTIONS
# -----------------------------------------------------------------------------
print("\n--- RAISING EXCEPTIONS ---")

def validate_temperature(temp: float):
    if not 0 <= temp <= 2:
        raise ValueError(f"Temperature must be 0-2, got {temp}")
    return temp

try:
    validate_temperature(0.7)
    print("  Valid temperature: 0.7")
    validate_temperature(5.0)
except ValueError as e:
    print(f"  Caught: {e}")

# -----------------------------------------------------------------------------
# CUSTOM EXCEPTIONS
# -----------------------------------------------------------------------------
print("\n--- CUSTOM EXCEPTIONS ---")

class LLMError(Exception):
    """Base exception for LLM errors."""
    pass

class RateLimitError(LLMError):
    """Raised when rate limit is exceeded."""
    def __init__(self, retry_after: int = 60):
        self.retry_after = retry_after
        super().__init__(f"Rate limited. Retry after {retry_after}s")

class TokenLimitError(LLMError):
    """Raised when token limit is exceeded."""
    pass

def call_api(tokens: int):
    if tokens > 4000:
        raise TokenLimitError(f"Token limit exceeded: {tokens} > 4000")
    return "Success"

try:
    call_api(5000)
except TokenLimitError as e:
    print(f"  Caught TokenLimitError: {e}")


# =============================================================================
# SECTION 8: IMPORTANT PATTERNS FOR GENAI
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 8: GENAI PATTERNS")
print("=" * 70)

# -----------------------------------------------------------------------------
# PARSING LLM RESPONSES
# -----------------------------------------------------------------------------
print("\n--- PARSING LLM RESPONSES ---")

import json

# Simulated LLM JSON response
llm_response = '{"intent": "greeting", "confidence": 0.95}'

def parse_response(response: str) -> dict:
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON", "raw": response}

parsed = parse_response(llm_response)
print(f"Parsed: {parsed}")

# -----------------------------------------------------------------------------
# BATCHING
# -----------------------------------------------------------------------------
print("\n--- BATCHING ---")

def batch(items, size):
    """Yield batches of items."""
    for i in range(0, len(items), size):
        yield items[i:i + size]

documents = list(range(10))
for i, b in enumerate(batch(documents, 3)):
    print(f"  Batch {i}: {b}")

# -----------------------------------------------------------------------------
# RETRY PATTERN
# -----------------------------------------------------------------------------
print("\n--- RETRY PATTERN ---")

import time
import random

def with_retry(func, max_retries=3, delay=1):
    """Execute function with retry logic."""
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            print(f"  Attempt {attempt + 1} failed: {e}")
            if attempt < max_retries - 1:
                time.sleep(delay * 0.01)  # Reduced for demo
    raise Exception("All retries failed")

def unreliable_api():
    if random.random() < 0.7:
        raise ConnectionError("Network error")
    return "Success!"

try:
    result = with_retry(unreliable_api)
    print(f"  Result: {result}")
except Exception as e:
    print(f"  Final error: {e}")


# =============================================================================
# QUICK REFERENCE
# =============================================================================

print("\n" + "=" * 70)
print("QUICK REFERENCE CARD")
print("=" * 70)

print("""
┌─────────────────────────────────────────────────────────────────────┐
│ PYTHON FUNDAMENTALS QUICK REFERENCE                                 │
├─────────────────────────────────────────────────────────────────────┤
│ COLLECTIONS:                                                        │
│   list = []     - mutable, ordered, duplicates OK                   │
│   dict = {}     - key-value pairs, fast lookup                      │
│   set = set()   - unique values only                                │
│   tuple = ()    - immutable, can be dict key                        │
├─────────────────────────────────────────────────────────────────────┤
│ COMPREHENSIONS:                                                     │
│   [x*2 for x in items]              - list                          │
│   {k: v for k, v in pairs}          - dict                          │
│   {x for x in items}                - set                           │
├─────────────────────────────────────────────────────────────────────┤
│ FUNCTIONS:                                                          │
│   def func(*args, **kwargs)         - flexible arguments            │
│   lambda x: x * 2                   - anonymous function            │
├─────────────────────────────────────────────────────────────────────┤
│ ERROR HANDLING:                                                     │
│   try/except/else/finally           - full pattern                  │
│   raise CustomError("msg")          - raise exceptions              │
├─────────────────────────────────────────────────────────────────────┤
│ STRING FORMATTING:                                                  │
│   f"Hello {name}"                   - f-string (preferred)          │
│   "Hello {}".format(name)           - .format()                     │
└─────────────────────────────────────────────────────────────────────┘
""")

print("\n✅ Python Fundamentals Complete!")
