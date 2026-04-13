"""
================================================================================
FAANG SYSTEM DESIGN FOR AI/ML SYSTEMS
================================================================================

System design questions specific to AI/ML roles at top tech companies.
Covers: RAG systems, LLM serving, real-time AI, recommendation systems, etc.
"""

print("=" * 70)
print("FAANG SYSTEM DESIGN FOR AI/ML SYSTEMS")
print("=" * 70)


# =============================================================================
# SYSTEM DESIGN 1: DESIGN A RAG SYSTEM FOR 100M DOCUMENTS
# =============================================================================

RAG_SYSTEM = """
================================================================================
DESIGN: RAG System for 100M Documents (Google/Meta Level)
================================================================================

REQUIREMENTS:
━━━━━━━━━━━━━
Functional:
- Index 100M documents (PDFs, web pages, internal docs)
- Sub-second query latency (p99 < 500ms)
- Support 10K queries per second
- Multi-tenant (1000+ organizations)
- Real-time document updates

Non-Functional:
- 99.9% availability
- Consistent responses
- Cost-effective at scale
- GDPR/compliance ready

CAPACITY ESTIMATION:
━━━━━━━━━━━━━━━━━━━━
Documents: 100M × 10KB avg = 1TB raw text
Chunks: 100M × 20 chunks/doc = 2B chunks
Embeddings: 2B × 1536 dims × 4 bytes = 12TB vectors
QPS: 10K queries/sec
Storage: ~15TB total (vectors + metadata + indices)

HIGH-LEVEL ARCHITECTURE:
━━━━━━━━━━━━━━━━━━━━━━━━

┌─────────────────────────────────────────────────────────────────────┐
│                           CLIENTS                                    │
└─────────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      API GATEWAY / LOAD BALANCER                     │
│                   (Rate limiting, Auth, Routing)                     │
└─────────────────────────────────────────────────────────────────────┘
                                │
                ┌───────────────┼───────────────┐
                ▼               ▼               ▼
┌─────────────────────┐ ┌─────────────────┐ ┌─────────────────────┐
│   QUERY SERVICE     │ │ INGESTION SVC   │ │  ADMIN SERVICE      │
│   (Stateless)       │ │ (Async Workers) │ │  (Config, Tenants)  │
└─────────────────────┘ └─────────────────┘ └─────────────────────┘
        │                       │
        │               ┌───────┴───────┐
        ▼               ▼               ▼
┌─────────────────┐ ┌─────────────┐ ┌─────────────┐
│ EMBEDDING SVC   │ │ CHUNKING    │ │ DOCUMENT    │
│ (GPU Cluster)   │ │ SERVICE     │ │ PROCESSOR   │
└─────────────────┘ └─────────────┘ └─────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    VECTOR DATABASE CLUSTER                           │
│              (Sharded by tenant_id, replicated)                      │
│   ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐       │
│   │ Shard 1 │ │ Shard 2 │ │ Shard 3 │ │ Shard N │ │ Replica │       │
│   └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘       │
└─────────────────────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────────┐
│                       LLM GATEWAY                                    │
│           (Load balancing, Caching, Rate limiting)                   │
│   ┌─────────────┐ ┌─────────────┐ ┌─────────────┐                   │
│   │ OpenAI Pool │ │ Anthropic   │ │ Self-hosted │                   │
│   └─────────────┘ └─────────────┘ └─────────────┘                   │
└─────────────────────────────────────────────────────────────────────┘

DEEP DIVE - VECTOR DATABASE:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Option 1: Pinecone (Managed)
- Pros: Fully managed, scales automatically
- Cons: Vendor lock-in, cost at scale

Option 2: Weaviate/Qdrant (Self-hosted K8s)
- Pros: Control, cost-effective at scale
- Cons: Operational overhead

Sharding Strategy:
- Shard by tenant_id (isolation)
- Secondary sharding by document_date (time-based queries)
- Replication factor: 3 (availability)

DEEP DIVE - EMBEDDING SERVICE:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
- GPU cluster (A100/H100) for batch embedding
- Batching: 32-64 texts per batch
- Caching: LRU cache for frequent queries
- Fallback: CPU inference for low-priority

QUERY FLOW:
━━━━━━━━━━━
1. User query → API Gateway (auth, rate limit)
2. Query Service → Embedding Service (embed query)
3. Query Service → Vector DB (ANN search, top 20)
4. Query Service → Reranker (rerank to top 5)
5. Query Service → LLM Gateway (generate response)
6. Return response (streaming)

HANDLING SCALE:
━━━━━━━━━━━━━━━
- Horizontal scaling: Add more query service pods
- Caching: Redis for frequent queries (~30% hit rate)
- CDN: Cache static responses
- Async ingestion: Queue-based document processing

FAILURE HANDLING:
━━━━━━━━━━━━━━━━━
- Circuit breaker for LLM APIs
- Fallback to cached responses
- Graceful degradation (return docs without generation)
- Dead letter queue for failed ingestion

COST OPTIMIZATION:
━━━━━━━━━━━━━━━━━━
- Tiered storage (hot/warm/cold)
- Smaller embedding model for low-priority
- Response caching (30% cost reduction)
- Spot instances for batch processing
"""
print(RAG_SYSTEM)


# =============================================================================
# SYSTEM DESIGN 2: REAL-TIME AI CHATBOT AT SCALE
# =============================================================================

CHATBOT_SYSTEM = """
================================================================================
DESIGN: Real-Time AI Chatbot (10M DAU) - Meta/Google Level
================================================================================

REQUIREMENTS:
━━━━━━━━━━━━━
- 10M daily active users
- Sub-second response time (streaming)
- Conversation history (30 days)
- Multi-modal (text, images)
- Personalization
- Safety/moderation

CAPACITY:
━━━━━━━━━━
- DAU: 10M
- Messages/user/day: 20
- Total messages/day: 200M
- Peak QPS: 200M / 86400 × 3 (peak factor) ≈ 7K QPS
- Storage: 200M × 500 bytes × 30 days = 3TB

ARCHITECTURE:
━━━━━━━━━━━━

┌─────────────────────────────────────────────────────────────────┐
│                    WebSocket Gateway                             │
│              (Sticky sessions, connection pooling)               │
└─────────────────────────────────────────────────────────────────┘
                              │
              ┌───────────────┼───────────────┐
              ▼               ▼               ▼
┌───────────────────┐ ┌───────────────┐ ┌───────────────────┐
│  Chat Service     │ │ Safety Filter │ │ Personalization   │
│  (Session mgmt)   │ │ (Pre/Post)    │ │ Service           │
└───────────────────┘ └───────────────┘ └───────────────────┘
              │
              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Message Queue (Kafka)                         │
│              (Decouple, buffer, replay)                          │
└─────────────────────────────────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    LLM Orchestrator                              │
│   ┌─────────────┐ ┌─────────────┐ ┌─────────────┐               │
│   │ Context Mgr │ │ Tool Router │ │ Response Gen│               │
│   └─────────────┘ └─────────────┘ └─────────────┘               │
└─────────────────────────────────────────────────────────────────┘
              │
    ┌─────────┼─────────┬─────────┐
    ▼         ▼         ▼         ▼
┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐
│ GPT-4 │ │Claude │ │Gemini │ │Local  │
│ Pool  │ │ Pool  │ │ Pool  │ │ LLM   │
└───────┘ └───────┘ └───────┘ └───────┘

DATA STORES:
━━━━━━━━━━━━
- Redis Cluster: Session state, recent context (TTL: 1hr)
- Cassandra: Message history (time-series optimized)
- PostgreSQL: User profiles, preferences
- S3: Attachments, images

STREAMING ARCHITECTURE:
━━━━━━━━━━━━━━━━━━━━━━━
1. WebSocket connection established
2. User message → Safety filter (async)
3. Context retrieval (Redis + Cassandra)
4. LLM streaming response
5. Token-by-token WebSocket push
6. Post-generation safety check
7. Async: Log, analytics, personalization update

SAFETY SYSTEM:
━━━━━━━━━━━━━━
Pre-generation:
- PII detection and masking
- Prompt injection detection
- Topic classification (block harmful)

Post-generation:
- Output toxicity filter
- Hallucination check
- Brand safety

PERSONALIZATION:
━━━━━━━━━━━━━━━━
- User embeddings (interests, style)
- Conversation summaries
- Preference learning (feedback loop)
- A/B testing for prompt variants
"""
print(CHATBOT_SYSTEM)


# =============================================================================
# SYSTEM DESIGN 3: ML MODEL SERVING PLATFORM
# =============================================================================

MODEL_SERVING = """
================================================================================
DESIGN: ML Model Serving Platform - Netflix/Uber Level
================================================================================

REQUIREMENTS:
━━━━━━━━━━━━━
- Serve 50+ ML models
- 1M predictions/second across all models
- p99 latency < 50ms
- Model versioning and A/B testing
- Auto-scaling
- Multi-framework (PyTorch, TensorFlow, ONNX)

ARCHITECTURE:
━━━━━━━━━━━━

┌─────────────────────────────────────────────────────────────────┐
│                    Model Registry                                │
│         (Versions, metadata, artifacts, lineage)                 │
│                     ┌─────────┐                                  │
│                     │  S3     │                                  │
│                     └─────────┘                                  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                 Model Deployment Controller                      │
│        (K8s operator, canary, rollback, scaling)                │
└─────────────────────────────────────────────────────────────────┘
                              │
              ┌───────────────┼───────────────┐
              ▼               ▼               ▼
┌───────────────────┐ ┌───────────────┐ ┌───────────────────┐
│   GPU Cluster     │ │  CPU Cluster  │ │  Edge Nodes       │
│   (Heavy models)  │ │  (Light)      │ │  (Low latency)    │
│                   │ │               │ │                   │
│ ┌───┐┌───┐┌───┐   │ │ ┌───┐┌───┐   │ │ ┌───┐┌───┐       │
│ │P1 ││P2 ││P3 │   │ │ │P4 ││P5 │   │ │ │E1 ││E2 │       │
│ └───┘└───┘└───┘   │ │ └───┘└───┘   │ │ └───┘└───┘       │
└───────────────────┘ └───────────────┘ └───────────────────┘

INFERENCE OPTIMIZATION:
━━━━━━━━━━━━━━━━━━━━━━━
1. Batching: Dynamic batching (wait up to 5ms)
2. Quantization: INT8 for 2-4x speedup
3. Caching: Feature cache, prediction cache
4. Model optimization: ONNX, TensorRT, vLLM
5. Speculative decoding: For LLMs

SCALING:
━━━━━━━━
- HPA (Horizontal Pod Autoscaler) on QPS
- Custom metrics: GPU utilization, queue depth
- Predictive scaling: Based on traffic patterns
- Multi-cluster: Regional deployment

A/B TESTING:
━━━━━━━━━━━━
- Traffic splitting at API gateway
- Feature flags for model versions
- Shadow mode: Run new model alongside
- Metrics: Latency, accuracy, business KPIs
"""
print(MODEL_SERVING)


# =============================================================================
# SYSTEM DESIGN 4: RECOMMENDATION SYSTEM
# =============================================================================

RECOMMENDATION = """
================================================================================
DESIGN: Real-Time Recommendation System - Netflix/YouTube Level
================================================================================

REQUIREMENTS:
━━━━━━━━━━━━━
- 100M users, 10M items
- Real-time personalization
- Cold start handling
- Diversity and exploration
- Explainability

TWO-TOWER ARCHITECTURE:
━━━━━━━━━━━━━━━━━━━━━━━

┌─────────────────┐           ┌─────────────────┐
│   User Tower    │           │   Item Tower    │
│                 │           │                 │
│ user_id         │           │ item_id         │
│ history         │           │ features        │
│ context         │           │ embeddings      │
│       ↓         │           │       ↓         │
│   Dense NN      │           │   Dense NN      │
│       ↓         │           │       ↓         │
│ User Embedding  │           │ Item Embedding  │
└────────┬────────┘           └────────┬────────┘
         │                             │
         └──────────┬──────────────────┘
                    ▼
            Dot Product / Cosine
                    ▼
               Top-K Items

PIPELINE:
━━━━━━━━━
1. CANDIDATE GENERATION (1000s → 100s):
   - ANN search on item embeddings
   - Rule-based filters (availability, geo)
   
2. RANKING (100s → 10s):
   - Deep ranking model
   - User-item features
   - Context features (time, device)
   
3. RE-RANKING (10s → final):
   - Diversity injection
   - Business rules
   - Freshness boost

REAL-TIME FEATURES:
━━━━━━━━━━━━━━━━━━━
- Feature Store (Feast/Tecton)
- Streaming: Kafka → Flink → Feature Store
- Batch: Spark → Feature Store
- Serving: Redis for low-latency lookup

COLD START:
━━━━━━━━━━━
New Users:
- Content-based (based on initial preferences)
- Popular items
- Explore/exploit balance

New Items:
- Content features only
- Boost in exploration
- Similar item mapping
"""
print(RECOMMENDATION)


# =============================================================================
# COMMON INTERVIEW QUESTIONS
# =============================================================================

INTERVIEW_QUESTIONS = """
================================================================================
COMMON FAANG SYSTEM DESIGN QUESTIONS FOR AI/ML
================================================================================

1. Design a fraud detection system (real-time, streaming)
2. Design a search autocomplete with ML ranking
3. Design a content moderation system
4. Design a voice assistant backend (Alexa/Siri)
5. Design a document understanding pipeline
6. Design an A/B testing platform for ML models
7. Design a feature store
8. Design a model monitoring system
9. Design an LLM gateway with rate limiting
10. Design a multi-modal search engine

FRAMEWORK FOR ANSWERING:
━━━━━━━━━━━━━━━━━━━━━━━━
1. CLARIFY (2-3 min):
   - Functional requirements
   - Non-functional (latency, scale, availability)
   - Constraints

2. ESTIMATE (2-3 min):
   - Users, QPS, storage
   - Back-of-envelope calculations

3. HIGH-LEVEL DESIGN (10 min):
   - Core components
   - Data flow
   - APIs

4. DEEP DIVE (15 min):
   - Pick 2-3 critical components
   - Trade-offs
   - Failure handling

5. WRAP UP (5 min):
   - Scaling
   - Monitoring
   - Future improvements

KEY TRADE-OFFS TO DISCUSS:
━━━━━━━━━━━━━━━━━━━━━━━━━━
- Latency vs Accuracy
- Cost vs Performance
- Consistency vs Availability
- Batch vs Real-time
- Self-hosted vs Managed
- Simple vs Complex (start simple!)
"""
print(INTERVIEW_QUESTIONS)


print("\n" + "=" * 70)
print("✅ FAANG SYSTEM DESIGN COMPLETE!")
print("=" * 70)
