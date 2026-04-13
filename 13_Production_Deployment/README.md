# Production Deployment

From the Agentic AI Roadmap - Phases 9, 10, 11

"Now think like system designer."

## Phase 9: Debugging & Observability

### Structured Logging
```python
logger.info("request_received", 
    trace_id=trace_id,
    query=query,
    tokens_used=150,
    latency_ms=120
)
```

### Distributed Tracing
```
Request
├── Retrieval (span)
│   ├── Embed query
│   └── Vector search
├── Generation (span)
│   └── LLM call
└── Response
```

### State Inspection
```python
# Checkpoint at each node
def checkpoint_state(node_name, state):
    checkpoints.append({
        "node": node_name,
        "state": state.copy(),
        "timestamp": time.time()
    })
```

## Phase 10: Production Engineering

### Rate Limiting
```python
class RateLimiter:
    def acquire(self, tokens=1):
        self._refill()
        if self.tokens >= tokens:
            self.tokens -= tokens
            return True
        return False
```

### Caching Embeddings
```python
class EmbeddingCache:
    def get_or_compute(self, text):
        cached = self.cache.get(hash(text))
        if cached:
            return cached
        
        embedding = compute_embedding(text)
        self.cache.set(hash(text), embedding)
        return embedding
```

### Exponential Backoff
```python
for attempt in range(max_retries):
    try:
        return api_call()
    except RateLimitError:
        delay = base_delay * (2 ** attempt)
        delay *= random.uniform(0.5, 1.5)  # Jitter
        await asyncio.sleep(delay)
```

### Guardrails
```python
# Input validation
def validate_input(text):
    if has_pii(text): return False, "PII detected"
    if len(text) > MAX_LENGTH: return False, "Too long"
    if is_injection(text): return False, "Injection attempt"
    return True, None

# Output validation
def validate_output(response, schema):
    if not is_valid_json(response): return False
    if has_harmful_content(response): return False
    if not matches_schema(response, schema): return False
    return True
```

## Phase 11: Scaling & Architecture

### Memory Persistence
```python
# Redis for session state
redis.set(f"session:{session_id}", state, ex=3600)

# PostgreSQL for long-term
db.save(user_id, conversation_history)

# Vector DB for semantic memory
vector_store.search(query_embedding, k=5)
```

### Distributed Vector DB
```
[Load Balancer]
      │
  ┌───┼───┐
  ▼   ▼   ▼
[S1] [S2] [S3]  ← Shards
```

### Horizontal Scaling
```
     [Load Balancer]
          │
    ┌─────┼─────┐
    ▼     ▼     ▼
 [API1] [API2] [API3]  (Stateless)
    │     │     │
    └─────┼─────┘
          │
    [Redis Cluster]    (State)
          │
    [Vector DB]        (Embeddings)
```

## Top Interview Questions

### Q1: Why is agent debugging hard?
Non-deterministic outputs, long chains, hidden reasoning, async complexity.

### Q2: What should you log?
Input, decisions, tool calls, intermediate steps, output, errors, tokens used.

### Q3: How to implement rate limiting?
Token bucket or sliding window. Track requests per period.
Handle 429 with exponential backoff.

### Q4: What to cache in RAG?
Embeddings, retrieved documents, LLM responses for repeated queries.

### Q5: How to detect prompt injection?
Pattern matching ("ignore previous", "system prompt").
LLM-based detection. Input/output filtering.

### Q6: How to persist agent memory?
Redis for session state (fast, TTL).
PostgreSQL for long-term (durable).
Vector DB for semantic search.

### Q7: How to scale RAG to millions of documents?
Distributed vector DB, shard by tenant, async ingestion, cache embeddings.

### Q8: How to ensure high availability?
Multiple API instances, load balancer, Redis cluster, vector DB replication.

### Q9: Design multi-tenant RAG.
Namespace isolation, tenant API keys, quotas, RBAC for documents.

### Q10: What metrics to track?
Latency (p50, p95, p99), error rate, token usage, cost, cache hit rate.
