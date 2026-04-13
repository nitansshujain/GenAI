# 🐍 Python Fundamentals

> Essential Python for GenAI Engineers

---

## 📚 Contents

| File | Topics |
|------|--------|
| `01_basics.py` | Variables, strings, collections, control flow |
| `02_oop_advanced.py` | Classes, inheritance, decorators, dataclasses |
| `03_async_programming.py` | Async/await, asyncio, parallel execution |
| `interview_questions.py` | 50+ Python interview Q&A |
| `design_patterns.py` | Singleton, Factory, Strategy, Decorator |
| `java_comparison.py` | Java vs Python side-by-side |

---

## 🔑 Key Concepts

### 1. Data Types
```python
# Mutable vs Immutable
list = [1, 2, 3]     # Mutable - can change
tuple = (1, 2, 3)    # Immutable - cannot change
dict = {"a": 1}      # Mutable - key-value pairs
set = {1, 2, 3}      # Mutable - unique values only
```

### 2. *args and **kwargs
```python
def flexible(*args, **kwargs):
    print(f"args: {args}")      # Tuple of positional args
    print(f"kwargs: {kwargs}")  # Dict of keyword args

flexible(1, 2, 3, name="AI", temp=0.7)
# args: (1, 2, 3)
# kwargs: {'name': 'AI', 'temp': 0.7}
```

### 3. List Comprehensions
```python
# Basic
squares = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16]

# With condition
evens = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]

# Dict comprehension
word_len = {w: len(w) for w in ["hello", "world"]}
```

### 4. Generators (Memory Efficient)
```python
# Generator expression - lazy evaluation
gen = (x**2 for x in range(1000000))  # No memory used yet

# Generator function
def token_stream(text):
    for word in text.split():
        yield word  # Yields one at a time
```

### 5. Decorators
```python
from functools import wraps

def retry(max_attempts=3):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for i in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if i == max_attempts - 1:
                        raise
        return wrapper
    return decorator

@retry(max_attempts=3)
def call_api():
    pass
```

### 6. Context Managers
```python
# Using class
class Timer:
    def __enter__(self):
        self.start = time.time()
        return self
    
    def __exit__(self, *args):
        print(f"Elapsed: {time.time() - self.start:.2f}s")

with Timer():
    # code to time
    pass
```

### 7. Async/Await
```python
import asyncio

async def fetch_data(url):
    await asyncio.sleep(1)  # Non-blocking
    return f"Data from {url}"

async def main():
    # Parallel execution
    results = await asyncio.gather(
        fetch_data("url1"),
        fetch_data("url2"),
        fetch_data("url3")
    )

asyncio.run(main())
```

---

## ❓ Top Interview Questions

### Q1: List vs Tuple?
**Answer:** List is mutable (can change), tuple is immutable (cannot change). Use tuple for fixed data, dict keys, function returns.

### Q2: What is GIL?
**Answer:** Global Interpreter Lock - allows only one thread to execute Python bytecode at a time. For I/O-bound tasks (like LLM API calls), use asyncio. For CPU-bound, use multiprocessing.

### Q3: Deep copy vs Shallow copy?
```python
import copy
original = [[1, 2], [3, 4]]
shallow = copy.copy(original)      # Same inner lists
deep = copy.deepcopy(original)     # Everything is new
```

### Q4: What are magic methods?
**Answer:** Special methods like `__init__`, `__str__`, `__len__`, `__eq__` that customize class behavior.

### Q5: Explain @property
```python
class Config:
    @property
    def temperature(self):
        return self._temp
    
    @temperature.setter
    def temperature(self, value):
        if not 0 <= value <= 2:
            raise ValueError("Must be 0-2")
        self._temp = value
```

---

## 🎯 GenAI-Specific Python

### Parsing LLM Responses
```python
import json

def parse_llm_response(response: str) -> dict:
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON", "raw": response}
```

### Batching for Embeddings
```python
def batch(items, size=100):
    for i in range(0, len(items), size):
        yield items[i:i + size]

for batch_items in batch(documents, size=100):
    embeddings = embed_batch(batch_items)
```

### Retry with Backoff
```python
import time
import random

def retry_with_backoff(func, max_retries=3):
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            delay = (2 ** attempt) + random.uniform(0, 1)
            time.sleep(delay)
```

---

## ✅ Checklist

- [ ] Understand mutable vs immutable
- [ ] Know *args and **kwargs
- [ ] Use list/dict comprehensions
- [ ] Understand generators
- [ ] Write decorators
- [ ] Use context managers
- [ ] Master async/await
- [ ] Know common magic methods
