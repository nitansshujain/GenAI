"""
================================================================================
RAG (Retrieval-Augmented Generation) - Complete Guide
================================================================================

Everything you need to know about RAG for interviews and production.

Topics:
1. RAG Fundamentals
2. Embeddings
3. Chunking Strategies
4. Vector Databases
5. Retrieval Methods
6. Advanced RAG Patterns
7. Evaluation
"""

import numpy as np
from dataclasses import dataclass
from typing import List, Dict, Optional, Tuple
from abc import ABC, abstractmethod

print("=" * 70)
print("RAG - COMPLETE GUIDE")
print("=" * 70)


# =============================================================================
# SECTION 1: RAG FUNDAMENTALS
# =============================================================================

print("\n" + "█" * 70)
print("SECTION 1: RAG FUNDAMENTALS")
print("█" * 70)

RAG_OVERVIEW = """
================================================================================
WHAT IS RAG?
================================================================================

RAG = Retrieval-Augmented Generation

PROBLEM: LLMs have limitations
- Knowledge cutoff date
- Can hallucinate
- No access to private data

SOLUTION: RAG
1. RETRIEVE relevant documents from your data
2. AUGMENT the prompt with those documents
3. GENERATE answer based on the context

================================================================================
RAG PIPELINE
================================================================================

INDEXING (Offline):
┌─────────────┐   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
│  Documents  │ → │   Chunk     │ → │   Embed     │ → │ Vector DB   │
└─────────────┘   └─────────────┘   └─────────────┘   └─────────────┘

RETRIEVAL (Online):
┌─────────────┐   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
│    Query    │ → │   Embed     │ → │   Search    │ → │  Top-K Docs │
└─────────────┘   └─────────────┘   └─────────────┘   └─────────────┘

GENERATION:
┌─────────────┐   ┌─────────────┐   ┌─────────────┐
│  Context +  │ → │     LLM     │ → │  Response   │
│    Query    │   │             │   │             │
└─────────────┘   └─────────────┘   └─────────────┘

================================================================================
WHY RAG vs FINE-TUNING?
================================================================================

┌────────────────┬────────────────────┬────────────────────┐
│                │ RAG                │ Fine-tuning        │
├────────────────┼────────────────────┼────────────────────┤
│ Knowledge      │ External, updatable│ Baked into model   │
│ Update speed   │ Instant            │ Hours/days         │
│ Cost           │ Low                │ High               │
│ Source citation│ Easy               │ Hard               │
│ Best for       │ Facts, docs        │ Style, format      │
└────────────────┴────────────────────┴────────────────────┘
"""
print(RAG_OVERVIEW)


# =============================================================================
# SECTION 2: EMBEDDINGS
# =============================================================================

print("\n" + "█" * 70)
print("SECTION 2: EMBEDDINGS")
print("█" * 70)

EMBEDDING_OVERVIEW = """
================================================================================
EMBEDDINGS
================================================================================

Embeddings = Dense vector representations that capture meaning

"Hello" → [0.1, -0.3, 0.8, 0.2, ...] (1536 dimensions)

KEY PROPERTY:
Similar meaning → Similar vectors (close in vector space)

POPULAR MODELS:
┌─────────────────────────────┬─────────┬─────────────┐
│ Model                       │ Dims    │ Use Case    │
├─────────────────────────────┼─────────┼─────────────┤
│ text-embedding-3-small      │ 1536    │ General     │
│ text-embedding-3-large      │ 3072    │ High accuracy│
│ text-embedding-ada-002      │ 1536    │ Legacy      │
│ all-MiniLM-L6-v2            │ 384     │ Fast/local  │
│ BAAI/bge-large-en           │ 1024    │ Open source │
└─────────────────────────────┴─────────┴─────────────┘
"""
print(EMBEDDING_OVERVIEW)


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    """Compute cosine similarity between two vectors."""
    dot = np.dot(a, b)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    return dot / (norm_a * norm_b) if norm_a and norm_b else 0.0


print("\n--- Embedding Example ---")

# Simulated embeddings (in reality, use OpenAI API)
class MockEmbedder:
    def embed(self, text: str) -> np.ndarray:
        np.random.seed(hash(text) % 2**32)
        return np.random.randn(8)

embedder = MockEmbedder()

texts = ["Hello world", "Hi there", "Goodbye"]
embeddings = [embedder.embed(t) for t in texts]

print("Similarity matrix:")
for i, t1 in enumerate(texts):
    for j, t2 in enumerate(texts):
        sim = cosine_similarity(embeddings[i], embeddings[j])
        print(f"  '{t1}' vs '{t2}': {sim:.3f}")


# =============================================================================
# SECTION 3: CHUNKING STRATEGIES
# =============================================================================

print("\n" + "█" * 70)
print("SECTION 3: CHUNKING STRATEGIES")
print("█" * 70)

CHUNKING_OVERVIEW = """
================================================================================
CHUNKING STRATEGIES
================================================================================

WHY CHUNK?
- Embeddings work better on focused content
- Fit within model context limits
- More precise retrieval

TRADE-OFFS:
- Too small: Loses context
- Too large: Less precise, noise in retrieval

RECOMMENDED SIZES:
- General: 256-512 tokens
- Code: By function/class
- Legal: By section
- Q&A: By question-answer pair
"""
print(CHUNKING_OVERVIEW)


# Character-based chunking
def chunk_by_characters(text: str, size: int = 500, overlap: int = 50) -> List[str]:
    """Simple character-based chunking with overlap."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks


# Recursive character chunking
def chunk_recursive(
    text: str,
    chunk_size: int = 500,
    separators: List[str] = ["\n\n", "\n", ". ", " "]
) -> List[str]:
    """Recursively split text using different separators."""
    chunks = []
    
    for sep in separators:
        if sep in text:
            parts = text.split(sep)
            for part in parts:
                if len(part) <= chunk_size:
                    if part.strip():
                        chunks.append(part.strip())
                else:
                    # Recurse with next separator
                    chunks.extend(chunk_recursive(
                        part, chunk_size, separators[separators.index(sep)+1:]
                    ))
            return chunks
    
    # Fallback: character split
    return chunk_by_characters(text, chunk_size)


# Sentence-based chunking
def chunk_by_sentences(text: str, max_sentences: int = 5) -> List[str]:
    """Split by sentence boundaries."""
    import re
    sentences = re.split(r'(?<=[.!?])\s+', text)
    
    chunks = []
    for i in range(0, len(sentences), max_sentences):
        chunk = ' '.join(sentences[i:i + max_sentences])
        if chunk.strip():
            chunks.append(chunk.strip())
    return chunks


print("\n--- Chunking Examples ---")
sample_text = """
Machine learning is a subset of artificial intelligence. It enables computers to learn from data.

Deep learning is a subset of machine learning. It uses neural networks with many layers.

Natural language processing deals with text and speech. It powers chatbots and translators.
"""

print("Character chunks:", len(chunk_by_characters(sample_text, 100, 20)))
print("Sentence chunks:", len(chunk_by_sentences(sample_text, 2)))


# =============================================================================
# SECTION 4: VECTOR DATABASES
# =============================================================================

print("\n" + "█" * 70)
print("SECTION 4: VECTOR DATABASES")
print("█" * 70)

VECTORDB_OVERVIEW = """
================================================================================
VECTOR DATABASE COMPARISON
================================================================================

┌────────────┬─────────────┬─────────────┬─────────────┬─────────────┐
│ Database   │ Type        │ Hosting     │ Scale       │ Best For    │
├────────────┼─────────────┼─────────────┼─────────────┼─────────────┤
│ ChromaDB   │ Embedded    │ Local       │ <1M vectors │ Prototyping │
│ Pinecone   │ Managed     │ Cloud       │ Billions    │ Production  │
│ Weaviate   │ Self-hosted │ Any         │ Large       │ Flexibility │
│ Qdrant     │ Self-hosted │ Any         │ Large       │ Performance │
│ pgvector   │ PostgreSQL  │ Any         │ Medium      │ Existing PG │
│ FAISS      │ In-memory   │ Local       │ Medium      │ Speed       │
│ Milvus     │ Self-hosted │ Any         │ Massive     │ Scale       │
└────────────┴─────────────┴─────────────┴─────────────┴─────────────┘

SELECTION CRITERIA:
1. Scale: How many vectors?
2. Hosting: Managed vs self-hosted?
3. Features: Filtering, hybrid search?
4. Integration: Existing infrastructure?
5. Cost: Budget constraints?
"""
print(VECTORDB_OVERVIEW)


# Simple vector store implementation
@dataclass
class Document:
    """Document with embedding and metadata."""
    id: str
    text: str
    embedding: np.ndarray
    metadata: Dict = None


class VectorStore:
    """Simple in-memory vector store."""
    
    def __init__(self):
        self.documents: Dict[str, Document] = {}
    
    def add(self, doc: Document) -> None:
        """Add document to store."""
        self.documents[doc.id] = doc
    
    def search(
        self,
        query_embedding: np.ndarray,
        k: int = 5,
        filter_fn: Optional[callable] = None
    ) -> List[Tuple[Document, float]]:
        """Search for similar documents."""
        results = []
        
        for doc in self.documents.values():
            # Apply filter if provided
            if filter_fn and not filter_fn(doc):
                continue
            
            # Compute similarity
            similarity = cosine_similarity(query_embedding, doc.embedding)
            results.append((doc, similarity))
        
        # Sort by similarity (descending)
        results.sort(key=lambda x: x[1], reverse=True)
        
        return results[:k]
    
    def delete(self, doc_id: str) -> bool:
        """Delete document by ID."""
        if doc_id in self.documents:
            del self.documents[doc_id]
            return True
        return False


print("\n--- Vector Store Example ---")
store = VectorStore()

# Add documents
for i, text in enumerate(["Python programming", "Machine learning", "Web development"]):
    doc = Document(
        id=f"doc_{i}",
        text=text,
        embedding=embedder.embed(text),
        metadata={"category": "tech"}
    )
    store.add(doc)

# Search
query_emb = embedder.embed("coding in Python")
results = store.search(query_emb, k=2)

print(f"Query: 'coding in Python'")
print(f"Results:")
for doc, score in results:
    print(f"  {score:.3f}: {doc.text}")


# =============================================================================
# SECTION 5: RETRIEVAL METHODS
# =============================================================================

print("\n" + "█" * 70)
print("SECTION 5: RETRIEVAL METHODS")
print("█" * 70)

RETRIEVAL_OVERVIEW = """
================================================================================
RETRIEVAL METHODS
================================================================================

1. SEMANTIC SEARCH (Embeddings)
   - Convert query → embedding
   - Find similar embeddings
   - Good for: meaning, synonyms

2. KEYWORD SEARCH (BM25)
   - Traditional text search
   - Good for: exact terms, rare words

3. HYBRID SEARCH
   - Combine semantic + keyword
   - Best of both worlds
   - score = α × semantic + (1-α) × keyword

4. RERANKING
   - Initial retrieval: Get top 20-50 (fast)
   - Rerank with cross-encoder (accurate)
   - Return top 5

================================================================================
"""
print(RETRIEVAL_OVERVIEW)


# Hybrid search implementation
def bm25_score(query_terms: List[str], doc_terms: List[str], k1: float = 1.5, b: float = 0.75) -> float:
    """Simplified BM25 scoring."""
    score = 0.0
    doc_len = len(doc_terms)
    avg_doc_len = 10  # Simplified
    
    for term in query_terms:
        tf = doc_terms.count(term)
        idf = 1.0  # Simplified
        numerator = tf * (k1 + 1)
        denominator = tf + k1 * (1 - b + b * doc_len / avg_doc_len)
        score += idf * numerator / denominator
    
    return score


def hybrid_search(
    query: str,
    documents: List[Document],
    query_embedding: np.ndarray,
    alpha: float = 0.7  # Weight for semantic
) -> List[Tuple[Document, float]]:
    """Combine semantic and keyword search."""
    results = []
    query_terms = query.lower().split()
    
    for doc in documents:
        # Semantic score
        semantic_score = cosine_similarity(query_embedding, doc.embedding)
        
        # Keyword score (BM25)
        doc_terms = doc.text.lower().split()
        keyword_score = bm25_score(query_terms, doc_terms)
        
        # Normalize keyword score to 0-1 range
        keyword_score = min(keyword_score / 10, 1.0)
        
        # Combined score
        combined = alpha * semantic_score + (1 - alpha) * keyword_score
        results.append((doc, combined))
    
    results.sort(key=lambda x: x[1], reverse=True)
    return results


print("\n--- Hybrid Search Example ---")
# Would use real embeddings and BM25 in production
print("Hybrid search combines semantic + keyword for better results")


# =============================================================================
# SECTION 6: ADVANCED RAG PATTERNS
# =============================================================================

print("\n" + "█" * 70)
print("SECTION 6: ADVANCED RAG PATTERNS")
print("█" * 70)

ADVANCED_RAG = """
================================================================================
ADVANCED RAG PATTERNS
================================================================================

1. ADAPTIVE RAG
   - Decide WHEN to retrieve
   - Factual question → Retrieve
   - General chat → No retrieval
   
2. CORRECTIVE RAG
   - Check retrieval quality
   - If low relevance → retry with different query
   - Or fallback to web search

3. SELF-RAG
   - LLM decides:
     - Whether to retrieve
     - Which docs to use
     - Whether answer is good

4. AGENTIC RAG
   - Agent controls retrieval strategy
   - Multiple retrieval tools
   - Iterative retrieval

5. HyDE (Hypothetical Document Embeddings)
   - Generate hypothetical answer
   - Use it for retrieval
   - Better query-document matching

================================================================================
"""
print(ADVANCED_RAG)


# Adaptive RAG implementation
class AdaptiveRAG:
    """Decide when retrieval is needed."""
    
    def classify_query(self, query: str) -> str:
        """Classify query type (mock)."""
        factual_keywords = ["what", "who", "when", "how", "explain", "define"]
        
        query_lower = query.lower()
        for keyword in factual_keywords:
            if keyword in query_lower:
                return "factual"
        
        if "?" not in query:
            return "statement"
        
        return "general"
    
    def should_retrieve(self, query: str) -> bool:
        """Decide if retrieval is needed."""
        query_type = self.classify_query(query)
        return query_type == "factual"


# HyDE implementation
class HyDE:
    """Hypothetical Document Embeddings."""
    
    def __init__(self, embedder):
        self.embedder = embedder
    
    def generate_hypothetical(self, query: str) -> str:
        """Generate hypothetical answer (mock)."""
        # In production: use LLM to generate
        return f"A comprehensive answer to: {query}"
    
    def search(self, query: str, vector_store: VectorStore, k: int = 5):
        """Search using HyDE."""
        # 1. Generate hypothetical document
        hypothetical = self.generate_hypothetical(query)
        
        # 2. Embed hypothetical (not original query)
        hyde_embedding = self.embedder.embed(hypothetical)
        
        # 3. Search with hypothetical embedding
        return vector_store.search(hyde_embedding, k)


print("\n--- Adaptive RAG Example ---")
adaptive = AdaptiveRAG()
queries = ["What is RAG?", "Hi there!", "Tell me about yourself"]
for q in queries:
    should_retrieve = adaptive.should_retrieve(q)
    print(f"  '{q}' → Retrieve: {should_retrieve}")


# =============================================================================
# SECTION 7: RAG EVALUATION
# =============================================================================

print("\n" + "█" * 70)
print("SECTION 7: RAG EVALUATION")
print("█" * 70)

EVALUATION_OVERVIEW = """
================================================================================
RAG EVALUATION METRICS
================================================================================

RETRIEVAL METRICS:
┌─────────────────┬────────────────────────────────────────────┐
│ Metric          │ Description                                │
├─────────────────┼────────────────────────────────────────────┤
│ Precision@K     │ % of retrieved docs that are relevant     │
│ Recall@K        │ % of relevant docs that were retrieved    │
│ MRR             │ Rank of first relevant result             │
│ NDCG            │ Position-weighted relevance               │
└─────────────────┴────────────────────────────────────────────┘

GENERATION METRICS:
┌─────────────────┬────────────────────────────────────────────┐
│ Metric          │ Description                                │
├─────────────────┼────────────────────────────────────────────┤
│ Faithfulness    │ Is answer supported by context?           │
│ Relevance       │ Does answer address the question?         │
│ Groundedness    │ Is answer grounded in retrieved docs?     │
│ Completeness    │ Does answer cover all aspects?            │
└─────────────────┴────────────────────────────────────────────┘

LLM-AS-JUDGE:
Use another LLM to evaluate responses against criteria.
"""
print(EVALUATION_OVERVIEW)


def precision_at_k(retrieved: List[str], relevant: List[str], k: int) -> float:
    """Calculate precision@k."""
    retrieved_k = retrieved[:k]
    relevant_set = set(relevant)
    hits = sum(1 for doc in retrieved_k if doc in relevant_set)
    return hits / k


def recall_at_k(retrieved: List[str], relevant: List[str], k: int) -> float:
    """Calculate recall@k."""
    if not relevant:
        return 0.0
    retrieved_k = retrieved[:k]
    relevant_set = set(relevant)
    hits = sum(1 for doc in retrieved_k if doc in relevant_set)
    return hits / len(relevant)


def mrr(retrieved: List[str], relevant: List[str]) -> float:
    """Calculate Mean Reciprocal Rank."""
    relevant_set = set(relevant)
    for i, doc in enumerate(retrieved):
        if doc in relevant_set:
            return 1.0 / (i + 1)
    return 0.0


print("\n--- Evaluation Example ---")
retrieved = ["doc1", "doc2", "doc3", "doc4", "doc5"]
relevant = ["doc1", "doc4"]

print(f"Precision@3: {precision_at_k(retrieved, relevant, 3):.2f}")
print(f"Recall@3: {recall_at_k(retrieved, relevant, 3):.2f}")
print(f"MRR: {mrr(retrieved, relevant):.2f}")


# LLM-as-Judge implementation
def llm_judge_faithfulness(context: str, answer: str) -> dict:
    """
    Use LLM to judge faithfulness (mock).
    
    In production, call actual LLM with structured prompt.
    """
    prompt = f"""
    Evaluate if the answer is faithful to the context.
    
    Context: {context}
    Answer: {answer}
    
    Score (1-5):
    Reasoning:
    """
    
    # Mock response
    return {
        "score": 4,
        "reasoning": "Answer is mostly supported by context"
    }


print("\n--- LLM-as-Judge Example ---")
result = llm_judge_faithfulness(
    context="RAG combines retrieval with generation.",
    answer="RAG retrieves documents and uses them for generation."
)
print(f"Faithfulness score: {result['score']}/5")


# =============================================================================
# COMPLETE RAG IMPLEMENTATION
# =============================================================================

print("\n" + "█" * 70)
print("COMPLETE RAG IMPLEMENTATION")
print("█" * 70)


class ProductionRAG:
    """
    Production-ready RAG implementation.
    """
    
    def __init__(self, embedder, vector_store: VectorStore):
        self.embedder = embedder
        self.vector_store = vector_store
        self.adaptive = AdaptiveRAG()
    
    def index_documents(self, texts: List[str], metadatas: List[Dict] = None) -> int:
        """Index documents."""
        count = 0
        for i, text in enumerate(texts):
            # Chunk
            chunks = chunk_by_sentences(text, max_sentences=3)
            
            for j, chunk in enumerate(chunks):
                doc = Document(
                    id=f"doc_{i}_{j}",
                    text=chunk,
                    embedding=self.embedder.embed(chunk),
                    metadata=metadatas[i] if metadatas else {}
                )
                self.vector_store.add(doc)
                count += 1
        
        return count
    
    def retrieve(
        self,
        query: str,
        k: int = 5,
        use_hyde: bool = False
    ) -> List[Document]:
        """Retrieve relevant documents."""
        # Check if retrieval needed
        if not self.adaptive.should_retrieve(query):
            return []
        
        # Get query embedding
        if use_hyde:
            hypothetical = f"Comprehensive answer about: {query}"
            query_emb = self.embedder.embed(hypothetical)
        else:
            query_emb = self.embedder.embed(query)
        
        # Search
        results = self.vector_store.search(query_emb, k)
        
        return [doc for doc, score in results]
    
    def generate_prompt(self, query: str, context: List[Document]) -> str:
        """Create prompt with context."""
        if not context:
            return f"Question: {query}\n\nAnswer:"
        
        context_str = "\n\n".join([f"[{i+1}] {doc.text}" for i, doc in enumerate(context)])
        
        return f"""Based on the following context, answer the question.
If the context doesn't contain the answer, say "I don't have enough information."

Context:
{context_str}

Question: {query}

Answer:"""
    
    def query(self, question: str, k: int = 3) -> str:
        """Full RAG pipeline."""
        # 1. Retrieve
        docs = self.retrieve(question, k)
        
        # 2. Generate prompt
        prompt = self.generate_prompt(question, docs)
        
        # 3. In production: call LLM
        # response = llm.generate(prompt)
        
        return prompt


print("\n--- Production RAG Example ---")
rag = ProductionRAG(embedder, VectorStore())

# Index documents
texts = [
    "RAG stands for Retrieval-Augmented Generation. It combines retrieval with LLM generation.",
    "Embeddings are vector representations of text that capture semantic meaning.",
    "Vector databases store embeddings and enable fast similarity search."
]
indexed = rag.index_documents(texts)
print(f"Indexed {indexed} chunks")

# Query
prompt = rag.query("What is RAG?")
print(f"\nGenerated prompt preview:\n{prompt[:300]}...")


# =============================================================================
# SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("✅ RAG GUIDE COMPLETE!")
print("=" * 70)
print("""
KEY TAKEAWAYS:
1. RAG = Retrieval + Augmentation + Generation
2. Choose chunking based on document type
3. Use hybrid search for best results
4. Rerank for precision
5. Evaluate both retrieval and generation
6. Consider advanced patterns for complex use cases
""")
