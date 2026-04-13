"""
================================================================================
SCALING & ARCHITECTURE - Complete Guide
================================================================================

From the Agentic AI Roadmap - Phase 11: Scaling & Architecture Thinking

"Since you like system design..."
"""

print("=" * 70)
print("SCALING & ARCHITECTURE - Complete Guide")
print("=" * 70)

import json
import time
import hashlib
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Callable
from datetime import datetime, timedelta
from enum import Enum
import asyncio


# =============================================================================
# SECTION 1: AGENT MEMORY PERSISTENCE
# =============================================================================

MEMORY_PERSISTENCE = """
================================================================================
SECTION 1: AGENT MEMORY PERSISTENCE
================================================================================

MEMORY TYPES:
━━━━━━━━━━━━━
1. SHORT-TERM: Current conversation (in state)
2. LONG-TERM: Persisted across sessions
3. WORKING: Active task context
4. EPISODIC: Past interaction summaries

STORAGE OPTIONS:
━━━━━━━━━━━━━━━━
1. Redis: Fast, good for session state
2. PostgreSQL: Durable, searchable
3. Vector DB: Semantic memory search
4. SQLite: Simple, local persistence
"""
print(MEMORY_PERSISTENCE)

print(">>> Memory Persistence Example")
print("-" * 40)


@dataclass
class Memory:
    """A memory entry."""
    id: str
    content: str
    memory_type: str  # short_term, long_term, episodic
    timestamp: float
    metadata: Dict[str, Any] = field(default_factory=dict)
    embedding: Optional[List[float]] = None


class MemoryStore:
    """Persistent memory store (mock Redis-like)."""
    
    def __init__(self):
        self.memories: Dict[str, Dict[str, Memory]] = {}  # user_id -> memories
        self.ttl: Dict[str, float] = {}  # For expiration
    
    def store(self, user_id: str, memory: Memory, ttl_seconds: int = None):
        """Store a memory."""
        if user_id not in self.memories:
            self.memories[user_id] = {}
        
        self.memories[user_id][memory.id] = memory
        
        if ttl_seconds:
            self.ttl[f"{user_id}:{memory.id}"] = time.time() + ttl_seconds
    
    def get(self, user_id: str, memory_id: str) -> Optional[Memory]:
        """Get a specific memory."""
        # Check expiration
        key = f"{user_id}:{memory_id}"
        if key in self.ttl and time.time() > self.ttl[key]:
            del self.memories[user_id][memory_id]
            del self.ttl[key]
            return None
        
        return self.memories.get(user_id, {}).get(memory_id)
    
    def get_recent(self, user_id: str, limit: int = 10) -> List[Memory]:
        """Get recent memories for a user."""
        if user_id not in self.memories:
            return []
        
        memories = list(self.memories[user_id].values())
        memories.sort(key=lambda m: m.timestamp, reverse=True)
        return memories[:limit]
    
    def search_semantic(self, user_id: str, query_embedding: List[float], 
                        k: int = 5) -> List[Memory]:
        """Search memories by semantic similarity (mock)."""
        # In production: Use vector similarity search
        return self.get_recent(user_id, k)


# Demo memory persistence
store = MemoryStore()
user_id = "user_123"

# Store memories
memories = [
    Memory(
        id="mem_1",
        content="User prefers concise answers",
        memory_type="long_term",
        timestamp=time.time()
    ),
    Memory(
        id="mem_2", 
        content="Discussed RAG architecture",
        memory_type="episodic",
        timestamp=time.time()
    )
]

for mem in memories:
    store.store(user_id, mem)
    print(f"  Stored: {mem.memory_type} - {mem.content[:40]}...")

# Retrieve
recent = store.get_recent(user_id)
print(f"\n  Retrieved {len(recent)} memories for {user_id}")


# =============================================================================
# SECTION 2: REDIS FOR SESSION STATE
# =============================================================================

REDIS_SESSION = """
================================================================================
SECTION 2: REDIS FOR SESSION STATE
================================================================================

WHY REDIS:
━━━━━━━━━━
1. Fast in-memory access
2. TTL for automatic expiration
3. Distributed (works across instances)
4. Pub/sub for real-time updates

DATA TO STORE:
━━━━━━━━━━━━━━
- Conversation history
- User preferences
- Rate limit counters
- Cache entries
- Session tokens

PATTERNS:
━━━━━━━━━
- String: Simple key-value
- Hash: User data fields
- List: Message history
- Sorted Set: Rankings, leaderboards
"""
print(REDIS_SESSION)

print(">>> Redis Session Store Example")
print("-" * 40)


class RedisSessionStore:
    """Mock Redis session store."""
    
    def __init__(self):
        self.data: Dict[str, Any] = {}
        self.ttls: Dict[str, float] = {}
    
    def set(self, key: str, value: Any, ttl_seconds: int = None):
        """Set a value."""
        self.data[key] = json.dumps(value) if not isinstance(value, str) else value
        if ttl_seconds:
            self.ttls[key] = time.time() + ttl_seconds
    
    def get(self, key: str) -> Optional[Any]:
        """Get a value."""
        if key in self.ttls and time.time() > self.ttls[key]:
            del self.data[key]
            del self.ttls[key]
            return None
        
        value = self.data.get(key)
        if value:
            try:
                return json.loads(value)
            except:
                return value
        return None
    
    def hset(self, key: str, field: str, value: Any):
        """Set hash field."""
        if key not in self.data:
            self.data[key] = {}
        self.data[key][field] = value
    
    def hget(self, key: str, field: str) -> Optional[Any]:
        """Get hash field."""
        return self.data.get(key, {}).get(field)
    
    def lpush(self, key: str, *values):
        """Push to list."""
        if key not in self.data:
            self.data[key] = []
        for v in values:
            self.data[key].insert(0, v)
    
    def lrange(self, key: str, start: int, end: int) -> List:
        """Get list range."""
        lst = self.data.get(key, [])
        if end == -1:
            return lst[start:]
        return lst[start:end+1]


# Demo Redis session
redis = RedisSessionStore()

# Store session data
session_id = "sess_abc123"
redis.set(f"session:{session_id}", {
    "user_id": "user_123",
    "created_at": datetime.now().isoformat()
}, ttl_seconds=3600)

# Store conversation as list
redis.lpush(f"conv:{session_id}", 
    {"role": "user", "content": "Hello"},
    {"role": "assistant", "content": "Hi there!"}
)

# User preferences as hash
redis.hset(f"user:user_123", "theme", "dark")
redis.hset(f"user:user_123", "language", "en")

print(f"  Session: {redis.get(f'session:{session_id}')}")
print(f"  Conversation: {redis.lrange(f'conv:{session_id}', 0, -1)}")
print(f"  Theme: {redis.hget('user:user_123', 'theme')}")


# =============================================================================
# SECTION 3: BACKGROUND WORKERS
# =============================================================================

BACKGROUND_WORKERS = """
================================================================================
SECTION 3: BACKGROUND WORKERS
================================================================================

USE CASES:
━━━━━━━━━━
1. Document ingestion (async)
2. Embedding generation
3. Report generation
4. Scheduled tasks
5. Webhook processing

TECHNOLOGIES:
━━━━━━━━━━━━━
- Celery (Python)
- RQ (Redis Queue)
- FastAPI BackgroundTasks
- AWS Lambda / Cloud Functions
"""
print(BACKGROUND_WORKERS)

print(">>> Background Worker Example")
print("-" * 40)


class TaskStatus(Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class BackgroundTask:
    """A background task."""
    id: str
    name: str
    args: Dict[str, Any]
    status: TaskStatus = TaskStatus.PENDING
    result: Optional[Any] = None
    error: Optional[str] = None
    created_at: float = field(default_factory=time.time)
    completed_at: Optional[float] = None


class TaskQueue:
    """Simple background task queue."""
    
    def __init__(self):
        self.tasks: Dict[str, BackgroundTask] = {}
        self.handlers: Dict[str, Callable] = {}
    
    def register(self, name: str, handler: Callable):
        """Register a task handler."""
        self.handlers[name] = handler
    
    def enqueue(self, name: str, **kwargs) -> str:
        """Enqueue a task."""
        task_id = f"task_{len(self.tasks)}"
        task = BackgroundTask(
            id=task_id,
            name=name,
            args=kwargs
        )
        self.tasks[task_id] = task
        print(f"  Enqueued: {task_id} ({name})")
        return task_id
    
    def process_one(self) -> Optional[BackgroundTask]:
        """Process one pending task."""
        for task in self.tasks.values():
            if task.status == TaskStatus.PENDING:
                task.status = TaskStatus.RUNNING
                
                try:
                    handler = self.handlers.get(task.name)
                    if handler:
                        task.result = handler(**task.args)
                        task.status = TaskStatus.COMPLETED
                    else:
                        raise ValueError(f"Unknown task: {task.name}")
                except Exception as e:
                    task.status = TaskStatus.FAILED
                    task.error = str(e)
                
                task.completed_at = time.time()
                return task
        return None
    
    def get_status(self, task_id: str) -> Optional[TaskStatus]:
        """Get task status."""
        task = self.tasks.get(task_id)
        return task.status if task else None


# Demo background tasks
queue = TaskQueue()

# Register handlers
def process_document(doc_id: str, doc_path: str):
    time.sleep(0.1)  # Simulate work
    return {"chunks": 10, "doc_id": doc_id}

def generate_embeddings(text: str):
    return [0.1] * 384

queue.register("process_document", process_document)
queue.register("generate_embeddings", generate_embeddings)

# Enqueue tasks
task1 = queue.enqueue("process_document", doc_id="doc_1", doc_path="/docs/file.pdf")
task2 = queue.enqueue("generate_embeddings", text="Hello world")

# Process tasks
print("\nProcessing tasks:")
while True:
    result = queue.process_one()
    if not result:
        break
    print(f"  Completed: {result.id} -> {result.status.value}")


# =============================================================================
# SECTION 4: QUEUE SYSTEMS
# =============================================================================

QUEUE_SYSTEMS = """
================================================================================
SECTION 4: QUEUE SYSTEMS
================================================================================

MESSAGE QUEUE PATTERNS:
━━━━━━━━━━━━━━━━━━━━━━━
1. POINT-TO-POINT: One producer, one consumer
2. PUB/SUB: Multiple subscribers
3. WORK QUEUE: Multiple workers, load balancing
4. REQUEST/REPLY: RPC-style

TECHNOLOGIES:
━━━━━━━━━━━━━
- Redis Streams
- RabbitMQ
- Kafka
- AWS SQS
- Google Pub/Sub

CONSIDERATIONS:
- At-least-once vs exactly-once delivery
- Message ordering
- Dead letter queues
- Retry policies
"""
print(QUEUE_SYSTEMS)

print(">>> Message Queue Example")
print("-" * 40)


class MessageQueue:
    """Simple in-memory message queue."""
    
    def __init__(self):
        self.queues: Dict[str, List[Dict]] = {}
        self.dead_letter: List[Dict] = []
    
    def publish(self, queue_name: str, message: Dict):
        """Publish message to queue."""
        if queue_name not in self.queues:
            self.queues[queue_name] = []
        
        msg = {
            "id": f"msg_{len(self.queues[queue_name])}",
            "data": message,
            "timestamp": time.time(),
            "attempts": 0
        }
        self.queues[queue_name].append(msg)
        print(f"  Published to {queue_name}: {msg['id']}")
    
    def consume(self, queue_name: str) -> Optional[Dict]:
        """Consume one message."""
        queue = self.queues.get(queue_name, [])
        if queue:
            return queue.pop(0)
        return None
    
    def ack(self, message: Dict):
        """Acknowledge message processing."""
        print(f"  Acknowledged: {message['id']}")
    
    def nack(self, message: Dict, max_retries: int = 3):
        """Negative acknowledge - retry or dead letter."""
        message["attempts"] += 1
        
        if message["attempts"] >= max_retries:
            self.dead_letter.append(message)
            print(f"  Moved to dead letter: {message['id']}")
        else:
            # Re-queue
            print(f"  Re-queued: {message['id']} (attempt {message['attempts']})")


mq = MessageQueue()

# Publish messages
mq.publish("document_processing", {"doc_id": "doc_1", "action": "embed"})
mq.publish("document_processing", {"doc_id": "doc_2", "action": "chunk"})

# Consume and process
while True:
    msg = mq.consume("document_processing")
    if not msg:
        break
    
    # Process (simulate)
    print(f"  Processing: {msg['data']}")
    mq.ack(msg)


# =============================================================================
# SECTION 5: DISTRIBUTED VECTOR DB
# =============================================================================

DISTRIBUTED_VECTOR_DB = """
================================================================================
SECTION 5: DISTRIBUTED VECTOR DB
================================================================================

SCALING CHALLENGES:
━━━━━━━━━━━━━━━━━━━
1. Billions of vectors
2. Sub-second latency
3. High availability
4. Consistent updates

DISTRIBUTED OPTIONS:
━━━━━━━━━━━━━━━━━━━━
- Pinecone: Fully managed, scales automatically
- Weaviate: Kubernetes-native, multi-tenant
- Qdrant: Rust-based, distributed mode
- Milvus: Cloud-native, Kubernetes
- pgvector + Citus: PostgreSQL sharding

SHARDING STRATEGIES:
━━━━━━━━━━━━━━━━━━━━
1. By namespace/tenant
2. By document source
3. By time range
4. Random (load balancing)
"""
print(DISTRIBUTED_VECTOR_DB)

print(">>> Distributed Vector DB Concepts")
print("-" * 40)


class ShardedVectorDB:
    """Mock sharded vector database."""
    
    def __init__(self, num_shards: int = 3):
        self.num_shards = num_shards
        self.shards: Dict[int, List[Dict]] = {i: [] for i in range(num_shards)}
    
    def _get_shard(self, doc_id: str) -> int:
        """Determine shard by consistent hashing."""
        hash_val = int(hashlib.md5(doc_id.encode()).hexdigest(), 16)
        return hash_val % self.num_shards
    
    def insert(self, doc_id: str, vector: List[float], metadata: Dict = None):
        """Insert vector into appropriate shard."""
        shard_id = self._get_shard(doc_id)
        self.shards[shard_id].append({
            "id": doc_id,
            "vector": vector,
            "metadata": metadata or {}
        })
        print(f"  Inserted {doc_id} → Shard {shard_id}")
    
    def search(self, query_vector: List[float], k: int = 5) -> List[Dict]:
        """Search across all shards (parallel in production)."""
        all_results = []
        
        # In production: Parallel search across shards
        for shard_id, shard_data in self.shards.items():
            # Mock similarity (would use actual cosine similarity)
            for doc in shard_data:
                all_results.append({
                    "id": doc["id"],
                    "score": 0.9,  # Mock score
                    "shard": shard_id
                })
        
        # Sort and return top k
        return all_results[:k]
    
    def get_stats(self) -> Dict:
        """Get shard statistics."""
        return {
            f"shard_{i}": len(docs) 
            for i, docs in self.shards.items()
        }


# Demo sharded vector DB
vdb = ShardedVectorDB(num_shards=3)

# Insert documents
for i in range(9):
    vdb.insert(f"doc_{i}", [0.1] * 384, {"source": f"source_{i % 3}"})

print(f"\nShard distribution: {vdb.get_stats()}")


# =============================================================================
# SECTION 6: HORIZONTAL SCALING
# =============================================================================

HORIZONTAL_SCALING = """
================================================================================
SECTION 6: HORIZONTAL SCALING
================================================================================

SCALING PATTERNS:
━━━━━━━━━━━━━━━━━
1. STATELESS SERVICES: Add more instances
2. LOAD BALANCING: Distribute requests
3. AUTOSCALING: Scale based on metrics
4. CACHING LAYER: Reduce backend load

ARCHITECTURE:
━━━━━━━━━━━━
     Load Balancer
          │
    ┌─────┼─────┐
    ▼     ▼     ▼
 [API1] [API2] [API3]  (Stateless FastAPI)
    │     │     │
    └─────┼─────┘
          │
    ┌─────┼─────┐
    ▼     ▼     ▼
 [Redis Cluster]       (Session, Cache)
          │
    ┌─────┼─────┐
    ▼     ▼     ▼
 [Vector DB Cluster]   (Embeddings)
"""
print(HORIZONTAL_SCALING)

print(">>> Load Balancer Example")
print("-" * 40)


class LoadBalancer:
    """Simple round-robin load balancer."""
    
    def __init__(self):
        self.servers: List[str] = []
        self.current_index = 0
        self.health: Dict[str, bool] = {}
    
    def add_server(self, server_url: str):
        """Add a server."""
        self.servers.append(server_url)
        self.health[server_url] = True
    
    def remove_server(self, server_url: str):
        """Remove a server."""
        if server_url in self.servers:
            self.servers.remove(server_url)
            del self.health[server_url]
    
    def get_server(self) -> Optional[str]:
        """Get next healthy server (round-robin)."""
        healthy = [s for s in self.servers if self.health.get(s, False)]
        if not healthy:
            return None
        
        server = healthy[self.current_index % len(healthy)]
        self.current_index += 1
        return server
    
    def mark_unhealthy(self, server_url: str):
        """Mark server as unhealthy."""
        self.health[server_url] = False
    
    def mark_healthy(self, server_url: str):
        """Mark server as healthy."""
        self.health[server_url] = True


# Demo load balancer
lb = LoadBalancer()
lb.add_server("http://api1:8000")
lb.add_server("http://api2:8000")
lb.add_server("http://api3:8000")

# Simulate requests
print("Request distribution:")
for i in range(6):
    server = lb.get_server()
    print(f"  Request {i+1} → {server}")


# =============================================================================
# SECTION 7: SYSTEM DESIGN EXAMPLES
# =============================================================================

SYSTEM_DESIGN = """
================================================================================
SECTION 7: SYSTEM DESIGN EXAMPLES
================================================================================

From roadmap: "Design Instagram-like AI assistant, Enterprise knowledge base"

ENTERPRISE KNOWLEDGE BASE DESIGN:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[Users] → [Load Balancer]
              │
        [API Gateway] ─── [Auth Service]
              │
        ┌─────┼─────┬─────────┐
        ▼     ▼     ▼         ▼
    [Query] [Ingest] [Admin] [Analytics]
        │     │
        │     └──→ [Doc Processing Queue]
        │                │
        │          [Worker Pool]
        │                │
        │          ┌─────┼─────┐
        │          ▼     ▼     ▼
        │      [Chunker] [Embedder] [Indexer]
        │                │
        └───────────────►│
                         ▼
                  [Vector DB Cluster]
                         │
        ┌────────────────┼────────────────┐
        ▼                ▼                ▼
    [Shard 1]        [Shard 2]        [Shard 3]
        │                │                │
        └────────────────┼────────────────┘
                         │
                  [LLM Gateway]
                         │
                    [Response]
"""
print(SYSTEM_DESIGN)

print(">>> System Design Component Summary")
print("-" * 40)

components = {
    "API Gateway": "Route requests, rate limiting, auth",
    "Query Service": "Handle search and Q&A requests",
    "Ingest Service": "Process new documents",
    "Worker Pool": "Background document processing",
    "Vector DB": "Store and search embeddings",
    "LLM Gateway": "Manage LLM API calls, caching",
    "Cache Layer": "Redis for sessions, embeddings",
    "Message Queue": "Async task distribution"
}

for name, desc in components.items():
    print(f"  {name}: {desc}")


# =============================================================================
# INTERVIEW QUESTIONS
# =============================================================================

INTERVIEW_QA = """
================================================================================
SCALING & ARCHITECTURE INTERVIEW QUESTIONS
================================================================================

Q1: How do you persist agent memory across sessions?
A: 1. Redis for session state (fast, TTL)
   2. PostgreSQL for long-term storage
   3. Vector DB for semantic memory search
   Use user_id + session_id as keys.

Q2: When would you use Redis vs PostgreSQL for memory?
A: Redis: Session state, cache, rate limits (fast, temporary)
   PostgreSQL: User profiles, conversation history (durable, queryable)
   Both: Redis as cache, PostgreSQL as source of truth.

Q3: How do you handle background document processing?
A: 1. Queue incoming documents (RabbitMQ, Redis, SQS)
   2. Worker pool processes (Celery, Lambda)
   3. Chunk → Embed → Index
   4. Store status for user tracking

Q4: How do you scale a RAG system to millions of documents?
A: 1. Distributed vector DB (Pinecone, Milvus)
   2. Shard by tenant/source
   3. Async ingestion with workers
   4. Cache frequently accessed embeddings

Q5: Design a multi-tenant RAG system.
A: 1. Namespace isolation in vector DB
   2. Tenant-specific API keys
   3. Resource quotas per tenant
   4. Separate indexes or metadata filtering
   5. RBAC for document access

Q6: How do you ensure high availability for AI systems?
A: 1. Multiple API instances behind load balancer
   2. Redis cluster for session state
   3. Vector DB replication
   4. Multi-region for disaster recovery
   5. Circuit breakers for LLM APIs

Q7: How do you handle LLM rate limits at scale?
A: 1. Multiple API keys/accounts
   2. Request queuing
   3. Exponential backoff
   4. Caching responses
   5. Fallback to smaller models

Q8: Design a real-time AI assistant with streaming.
A: 1. WebSocket or SSE for streaming
   2. Token-by-token response
   3. Client-side accumulation
   4. Heartbeat for connection health
   5. Graceful reconnection

Q9: How do you handle cold start latency?
A: 1. Warm-up containers
   2. Lazy load models
   3. Pre-computed embeddings
   4. Smaller models for initial response
   5. Progressive loading

Q10: How do you design for observability?
A: 1. Structured logging (JSON)
   2. Distributed tracing (trace_id)
   3. Metrics (latency, tokens, errors)
   4. Dashboards (Grafana)
   5. Alerting on anomalies
"""
print(INTERVIEW_QA)


# =============================================================================
# SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("✅ SCALING & ARCHITECTURE COMPLETE!")
print("=" * 70)
print("""
COVERED FROM ROADMAP PHASE 11:
✓ Agent memory persistence
✓ Redis for session state
✓ Background workers
✓ Queue systems
✓ Distributed vector DB
✓ Horizontal scaling
✓ System design examples
  - Enterprise knowledge base
  - Multi-tenant RAG
""")
