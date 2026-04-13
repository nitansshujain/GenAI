"""
================================================================================
ASYNC PROGRAMMING IN PYTHON - Essential for GenAI
================================================================================

Async is CRITICAL for GenAI applications:
- LLM API calls are I/O bound (waiting for response)
- Parallel embedding generation
- Streaming responses
- Web scraping for RAG

Topics:
1. Async/Await Basics
2. asyncio Fundamentals
3. Running Multiple Tasks
4. Async HTTP with httpx
5. Streaming Responses
6. Common Patterns
"""

import asyncio
from typing import List, AsyncIterator
import time

# =============================================================================
# SECTION 1: ASYNC/AWAIT BASICS
# =============================================================================

print("=" * 70)
print("SECTION 1: ASYNC/AWAIT BASICS")
print("=" * 70)

# -----------------------------------------------------------------------------
# Sync vs Async Comparison
# -----------------------------------------------------------------------------

def sync_fetch(url: str) -> str:
    """Synchronous - blocks while waiting."""
    time.sleep(0.1)  # Simulate network delay
    return f"Data from {url}"

async def async_fetch(url: str) -> str:
    """Asynchronous - yields control while waiting."""
    await asyncio.sleep(0.1)  # Non-blocking wait
    return f"Data from {url}"

# Running async function
print("\n--- Running async function ---")

async def demo_basic():
    result = await async_fetch("https://api.openai.com")
    print(f"Result: {result}")

asyncio.run(demo_basic())


# =============================================================================
# SECTION 2: ASYNCIO FUNDAMENTALS
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 2: ASYNCIO FUNDAMENTALS")
print("=" * 70)

# -----------------------------------------------------------------------------
# Multiple Tasks
# -----------------------------------------------------------------------------
print("\n--- Running Multiple Tasks ---")

async def call_llm(model: str, delay: float) -> str:
    """Simulate LLM API call."""
    print(f"  Starting {model}...")
    await asyncio.sleep(delay)
    print(f"  {model} complete!")
    return f"Response from {model}"

async def demo_sequential():
    """Sequential execution - slow!"""
    start = time.time()
    
    result1 = await call_llm("gpt-4", 0.2)
    result2 = await call_llm("claude", 0.2)
    result3 = await call_llm("gemini", 0.2)
    
    elapsed = time.time() - start
    print(f"Sequential: {elapsed:.2f}s")
    return [result1, result2, result3]

async def demo_parallel():
    """Parallel execution with asyncio.gather - fast!"""
    start = time.time()
    
    results = await asyncio.gather(
        call_llm("gpt-4", 0.2),
        call_llm("claude", 0.2),
        call_llm("gemini", 0.2)
    )
    
    elapsed = time.time() - start
    print(f"Parallel: {elapsed:.2f}s")
    return results

print("Sequential execution:")
asyncio.run(demo_sequential())

print("\nParallel execution:")
asyncio.run(demo_parallel())


# =============================================================================
# SECTION 3: GATHER VS TASKGROUP
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 3: GATHER AND ERROR HANDLING")
print("=" * 70)

async def maybe_fail(name: str, should_fail: bool) -> str:
    await asyncio.sleep(0.1)
    if should_fail:
        raise ValueError(f"{name} failed!")
    return f"{name} succeeded"

# -----------------------------------------------------------------------------
# asyncio.gather with return_exceptions
# -----------------------------------------------------------------------------
print("\n--- gather with return_exceptions ---")

async def demo_gather_exceptions():
    results = await asyncio.gather(
        maybe_fail("task1", False),
        maybe_fail("task2", True),   # Will fail
        maybe_fail("task3", False),
        return_exceptions=True  # Don't stop on error
    )
    
    for i, result in enumerate(results):
        if isinstance(result, Exception):
            print(f"  Task {i}: ERROR - {result}")
        else:
            print(f"  Task {i}: {result}")

asyncio.run(demo_gather_exceptions())

# -----------------------------------------------------------------------------
# Timeout
# -----------------------------------------------------------------------------
print("\n--- Timeout handling ---")

async def slow_task():
    await asyncio.sleep(5)  # Very slow
    return "Done"

async def demo_timeout():
    try:
        result = await asyncio.wait_for(slow_task(), timeout=0.5)
        print(f"Result: {result}")
    except asyncio.TimeoutError:
        print("  Task timed out!")

asyncio.run(demo_timeout())


# =============================================================================
# SECTION 4: ASYNC HTTP WITH HTTPX
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 4: ASYNC HTTP PATTERNS")
print("=" * 70)

# Simulating httpx behavior (actual code would use httpx)

async def simulated_api_call(endpoint: str, delay: float = 0.1) -> dict:
    """Simulate async HTTP call."""
    await asyncio.sleep(delay)
    return {"endpoint": endpoint, "status": "success"}

# -----------------------------------------------------------------------------
# Parallel API Calls
# -----------------------------------------------------------------------------
print("\n--- Parallel API Calls ---")

async def batch_api_calls(endpoints: List[str]) -> List[dict]:
    """Call multiple endpoints in parallel."""
    tasks = [simulated_api_call(ep) for ep in endpoints]
    results = await asyncio.gather(*tasks)
    return results

async def demo_batch_calls():
    endpoints = [
        "/embeddings",
        "/completions",
        "/chat"
    ]
    start = time.time()
    results = await batch_api_calls(endpoints)
    elapsed = time.time() - start
    
    print(f"  Called {len(results)} endpoints in {elapsed:.2f}s")
    for r in results:
        print(f"    {r}")

asyncio.run(demo_batch_calls())


# =============================================================================
# SECTION 5: ASYNC GENERATORS & STREAMING
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 5: ASYNC GENERATORS & STREAMING")
print("=" * 70)

# -----------------------------------------------------------------------------
# Async Generator
# -----------------------------------------------------------------------------
print("\n--- Async Generator ---")

async def stream_tokens(text: str, delay: float = 0.05) -> AsyncIterator[str]:
    """Simulate LLM token streaming."""
    words = text.split()
    for word in words:
        await asyncio.sleep(delay)
        yield word + " "

async def demo_streaming():
    print("  Streaming: ", end="", flush=True)
    async for token in stream_tokens("Hello, I am an AI assistant."):
        print(token, end="", flush=True)
    print()

asyncio.run(demo_streaming())

# -----------------------------------------------------------------------------
# Collecting Stream
# -----------------------------------------------------------------------------
print("\n--- Collecting Stream ---")

async def collect_stream(text: str) -> str:
    """Collect all tokens from stream."""
    chunks = []
    async for token in stream_tokens(text, delay=0.01):
        chunks.append(token)
    return "".join(chunks)

async def demo_collect():
    result = await collect_stream("This is a test response.")
    print(f"  Collected: {result}")

asyncio.run(demo_collect())


# =============================================================================
# SECTION 6: SEMAPHORES - RATE LIMITING
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 6: SEMAPHORES - RATE LIMITING")
print("=" * 70)

async def rate_limited_call(semaphore: asyncio.Semaphore, task_id: int) -> str:
    """API call with rate limiting."""
    async with semaphore:  # Only N concurrent
        print(f"  Task {task_id} starting...")
        await asyncio.sleep(0.2)
        print(f"  Task {task_id} done")
        return f"Result {task_id}"

async def demo_semaphore():
    """Limit concurrent API calls."""
    semaphore = asyncio.Semaphore(2)  # Max 2 concurrent
    
    tasks = [
        rate_limited_call(semaphore, i)
        for i in range(5)
    ]
    
    start = time.time()
    results = await asyncio.gather(*tasks)
    elapsed = time.time() - start
    
    print(f"  5 tasks with limit=2: {elapsed:.2f}s")

print("With semaphore (max 2 concurrent):")
asyncio.run(demo_semaphore())


# =============================================================================
# SECTION 7: ASYNC CONTEXT MANAGERS
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 7: ASYNC CONTEXT MANAGERS")
print("=" * 70)

class AsyncTimer:
    """Async context manager for timing."""
    
    async def __aenter__(self):
        self.start = time.time()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        self.elapsed = time.time() - self.start
        print(f"  Elapsed: {self.elapsed:.4f}s")

async def demo_async_context():
    async with AsyncTimer():
        await asyncio.sleep(0.1)
        print("  Work done!")

asyncio.run(demo_async_context())


# =============================================================================
# SECTION 8: REAL-WORLD PATTERNS
# =============================================================================

print("\n" + "=" * 70)
print("SECTION 8: REAL-WORLD PATTERNS")
print("=" * 70)

# -----------------------------------------------------------------------------
# Pattern 1: Parallel Embeddings with Batching
# -----------------------------------------------------------------------------
print("\n--- Pattern 1: Batch Embeddings ---")

async def embed_text(text: str) -> List[float]:
    """Simulate embedding call."""
    await asyncio.sleep(0.05)
    return [0.1, 0.2, 0.3]  # Fake embedding

async def embed_batch_parallel(texts: List[str], max_concurrent: int = 5) -> List[List[float]]:
    """Embed multiple texts with concurrency limit."""
    semaphore = asyncio.Semaphore(max_concurrent)
    
    async def limited_embed(text: str) -> List[float]:
        async with semaphore:
            return await embed_text(text)
    
    return await asyncio.gather(*[limited_embed(t) for t in texts])

async def demo_batch_embed():
    texts = [f"Document {i}" for i in range(10)]
    
    start = time.time()
    embeddings = await embed_batch_parallel(texts, max_concurrent=3)
    elapsed = time.time() - start
    
    print(f"  Embedded {len(embeddings)} texts in {elapsed:.2f}s")

asyncio.run(demo_batch_embed())

# -----------------------------------------------------------------------------
# Pattern 2: Retry with Backoff
# -----------------------------------------------------------------------------
print("\n--- Pattern 2: Retry with Backoff ---")

async def retry_with_backoff(
    coro_func,
    max_retries: int = 3,
    base_delay: float = 1.0
):
    """Retry async function with exponential backoff."""
    for attempt in range(max_retries):
        try:
            return await coro_func()
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            delay = base_delay * (2 ** attempt)
            print(f"  Attempt {attempt + 1} failed, retrying in {delay}s...")
            await asyncio.sleep(delay * 0.1)  # Shortened for demo

import random

async def flaky_api():
    if random.random() < 0.7:
        raise ConnectionError("Network error")
    return "Success!"

async def demo_retry():
    try:
        result = await retry_with_backoff(flaky_api, max_retries=5, base_delay=0.1)
        print(f"  Result: {result}")
    except ConnectionError:
        print("  All retries failed")

asyncio.run(demo_retry())

# -----------------------------------------------------------------------------
# Pattern 3: First Successful Response
# -----------------------------------------------------------------------------
print("\n--- Pattern 3: First Success (Racing) ---")

async def call_provider(name: str, delay: float, fail: bool = False) -> str:
    """Simulate calling different LLM providers."""
    await asyncio.sleep(delay)
    if fail:
        raise Exception(f"{name} failed")
    return f"{name} responded"

async def first_success(*coros):
    """Return first successful result."""
    done, pending = await asyncio.wait(
        [asyncio.create_task(c) for c in coros],
        return_when=asyncio.FIRST_COMPLETED
    )
    
    # Cancel pending tasks
    for task in pending:
        task.cancel()
    
    # Get first completed result
    for task in done:
        try:
            return task.result()
        except Exception:
            continue
    
    raise Exception("All tasks failed")

async def demo_racing():
    result = await first_success(
        call_provider("slow_provider", 0.5),
        call_provider("fast_provider", 0.1),
        call_provider("medium_provider", 0.3)
    )
    print(f"  First response: {result}")

asyncio.run(demo_racing())


# =============================================================================
# QUICK REFERENCE
# =============================================================================

print("\n" + "=" * 70)
print("ASYNC QUICK REFERENCE")
print("=" * 70)

print("""
┌─────────────────────────────────────────────────────────────────────┐
│ ASYNC QUICK REFERENCE                                               │
├─────────────────────────────────────────────────────────────────────┤
│ BASICS:                                                             │
│   async def func():        - Define async function                  │
│   await coro               - Wait for coroutine                     │
│   asyncio.run(coro)        - Run from sync code                     │
├─────────────────────────────────────────────────────────────────────┤
│ PARALLEL EXECUTION:                                                 │
│   asyncio.gather(*coros)           - Run all, get all results       │
│   asyncio.gather(..., return_exceptions=True)  - Don't stop on error│
│   asyncio.wait_for(coro, timeout)  - With timeout                   │
├─────────────────────────────────────────────────────────────────────┤
│ RATE LIMITING:                                                      │
│   semaphore = asyncio.Semaphore(n)                                  │
│   async with semaphore:                                             │
│       await api_call()                                              │
├─────────────────────────────────────────────────────────────────────┤
│ STREAMING:                                                          │
│   async def generator(): yield item    - Async generator            │
│   async for item in generator():       - Async iteration            │
├─────────────────────────────────────────────────────────────────────┤
│ CONTEXT MANAGERS:                                                   │
│   async with resource:     - Async context manager                  │
│   __aenter__, __aexit__    - Async magic methods                    │
├─────────────────────────────────────────────────────────────────────┤
│ COMMON LIBRARIES:                                                   │
│   httpx    - Async HTTP client                                      │
│   aiohttp  - Async HTTP client/server                               │
│   asyncpg  - Async PostgreSQL                                       │
└─────────────────────────────────────────────────────────────────────┘
""")

print("\n✅ Async Programming Complete!")
