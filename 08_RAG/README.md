# 📚 RAG (Retrieval-Augmented Generation)

> The most important technique for production LLM applications

---

## 📚 Contents

| File | Topics |
|------|--------|
| `01_rag_complete.py` | Full RAG implementation |
| `interview_questions.py` | 30+ RAG Q&A |

---

## 🔑 What is RAG?

```
RAG = Retrieval + Augmentation + Generation

Problem: LLMs have limitations
- Knowledge cutoff date
- Can hallucinate
- No access to your private data

Solution: RAG
1. RETRIEVE relevant documents from your data
2. AUGMENT the prompt with those documents
3. GENERATE answer grounded in context
```

---

## 📊 RAG Pipeline

### Indexing (Offline)
```
Documents → Chunk → Embed → Store in Vector DB

┌──────────┐   ┌─────────┐   ┌─────────┐   ┌───────────┐
│ Raw Docs │ → │ Chunker │ → │ Embedder│ → │ Vector DB │
└──────────┘   └─────────┘   └─────────┘   └───────────┘
```

### Retrieval (Online)
```
Query → Embed → Search → Top-K Documents

┌───────┐   ┌─────────┐   ┌───────────┐   ┌──────────┐
│ Query │ → │ Embedder│ → │ Vector DB │ → │ Top-K    │
└───────┘   └─────────┘   └───────────┘   └──────────┘
```

### Generation
```
Context + Query → LLM → Response

┌─────────────────────┐   ┌─────┐   ┌──────────┐
│ Context + Question  │ → │ LLM │ → │ Response │
└─────────────────────┘   └─────┘   └──────────┘
```

---

## 🧮 Embeddings

### What are embeddings?
```python
# Text → Dense vector that captures meaning
"Hello" → [0.1, -0.3, 0.8, 0.2, ...] (1536 dimensions)

# Similar meaning → Similar vectors
cosine_similarity("dog", "puppy") ≈ 0.9
cosine_similarity("dog", "computer") ≈ 0.2
```

### OpenAI Embeddings
```python
from openai import OpenAI

client = OpenAI()

response = client.embeddings.create(
    model="text-embedding-3-small",
    input="What is machine learning?"
)

embedding = response.data[0].embedding  # 1536-dim vector
```

### Cosine Similarity
```python
import numpy as np

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Range: -1 to 1 (1 = identical, 0 = unrelated)
```

---

## ✂️ Chunking Strategies

### Why chunk?
- Embeddings work better on focused content
- Fit within model context limits
- More precise retrieval

### Strategies
```python
# 1. Character-based (simple)
def chunk_by_chars(text, size=500, overlap=50):
    chunks = []
    for i in range(0, len(text), size - overlap):
        chunks.append(text[i:i + size])
    return chunks

# 2. Sentence-based (respects boundaries)
import re
def chunk_by_sentences(text, max_sentences=5):
    sentences = re.split(r'(?<=[.!?])\s+', text)
    chunks = []
    for i in range(0, len(sentences), max_sentences):
        chunks.append(' '.join(sentences[i:i + max_sentences]))
    return chunks

# 3. Recursive (best for documents)
# Split by paragraph → sentence → word
```

### Recommended sizes
```
General text:     256-512 tokens
Code:             By function/class
Legal documents:  By section
Q&A pairs:        By question-answer
```

---

## 🗄️ Vector Databases

### Comparison
```
┌────────────┬──────────────┬───────────────┐
│ Database   │ Best For     │ Scale         │
├────────────┼──────────────┼───────────────┤
│ ChromaDB   │ Prototyping  │ < 1M vectors  │
│ Pinecone   │ Production   │ Billions      │
│ Weaviate   │ Flexibility  │ Large         │
│ Qdrant     │ Performance  │ Large         │
│ pgvector   │ Existing PG  │ Medium        │
│ FAISS      │ Speed        │ Medium        │
└────────────┴──────────────┴───────────────┘
```

### ChromaDB Example
```python
import chromadb

client = chromadb.Client()
collection = client.create_collection("docs")

# Add documents
collection.add(
    documents=["RAG is retrieval augmented generation"],
    metadatas=[{"source": "article"}],
    ids=["doc1"]
)

# Query
results = collection.query(
    query_texts=["What is RAG?"],
    n_results=3
)
```

---

## 🔍 Retrieval Methods

### 1. Semantic Search (Embeddings)
```python
# Good for: meaning, synonyms
# Bad for: exact terms, rare words
query_embedding = embed(query)
results = vector_db.search(query_embedding, k=5)
```

### 2. Keyword Search (BM25)
```python
# Good for: exact matches, technical terms
# Bad for: synonyms, meaning
from rank_bm25 import BM25Okapi
bm25 = BM25Okapi(tokenized_docs)
scores = bm25.get_scores(tokenized_query)
```

### 3. Hybrid Search (Best)
```python
# Combine semantic + keyword
def hybrid_search(query, alpha=0.7):
    semantic = semantic_search(query)
    keyword = keyword_search(query)
    # Weighted combination
    return alpha * semantic + (1 - alpha) * keyword
```

### 4. Reranking
```python
# 1. Initial retrieval: Get top 20-50 (fast)
initial_results = vector_db.search(query, k=50)

# 2. Rerank with cross-encoder (accurate)
reranked = reranker.rerank(query, initial_results)

# 3. Return top 5
return reranked[:5]
```

---

## 🚀 Advanced RAG Patterns

### 1. Adaptive RAG
```python
# Decide WHEN to retrieve
def should_retrieve(query):
    if is_factual_question(query):
        return True  # "What is RAG?"
    elif is_chitchat(query):
        return False  # "Hi there!"
    else:
        return maybe_retrieve(query)
```

### 2. Corrective RAG
```python
# Check retrieval quality, retry if bad
def corrective_rag(query):
    docs = retrieve(query)
    
    if relevance_score(docs, query) < 0.5:
        # Rephrase and retry
        new_query = rephrase(query)
        docs = retrieve(new_query)
    
    return generate(docs, query)
```

### 3. HyDE (Hypothetical Document Embeddings)
```python
# Generate hypothetical answer, use for retrieval
def hyde_search(query):
    # 1. Generate hypothetical answer
    hypothetical = llm.generate(f"Answer: {query}")
    
    # 2. Embed hypothetical (not query)
    embedding = embed(hypothetical)
    
    # 3. Search with hypothetical embedding
    return vector_db.search(embedding)
```

### 4. Lost in the Middle
```python
# Problem: LLMs focus on beginning and end
# Solution: Put important docs first and last

def arrange_context(docs):
    sorted_docs = sorted(docs, key=lambda d: d.score, reverse=True)
    # Best at start, second-best at end
    return [sorted_docs[0]] + sorted_docs[2:] + [sorted_docs[1]]
```

---

## 📊 Evaluation Metrics

### Retrieval
```
Precision@K = relevant_retrieved / K
Recall@K = relevant_retrieved / total_relevant
MRR = 1 / rank_of_first_relevant
```

### Generation
```
Faithfulness: Is answer supported by context?
Relevance: Does answer address the question?
Groundedness: Is answer grounded in retrieved docs?
```

### LLM-as-Judge
```python
def evaluate_faithfulness(answer, context):
    prompt = f"""
    Is the answer faithful to the context?
    Context: {context}
    Answer: {answer}
    Score (1-5) and explain:
    """
    return llm.generate(prompt)
```

---

## ❓ Top Interview Questions

### Q1: What is RAG and why use it?
**Answer:** RAG = Retrieval-Augmented Generation. Combines retrieval with LLM generation. Benefits: reduces hallucination, enables up-to-date info, works with private data, provides source attribution.

### Q2: How do you choose chunk size?
**Answer:** Trade-off: Too small loses context, too large is imprecise. Typically 256-512 tokens with 10-20% overlap. Consider document structure.

### Q3: Vector DB vs traditional DB?
**Answer:** Vector DBs optimize for similarity search on high-dimensional vectors. Traditional DBs optimize for exact matches and relational queries.

### Q4: How do you handle no relevant documents?
```python
def rag_with_fallback(query, threshold=0.7):
    docs, scores = retrieve_with_scores(query)
    
    if max(scores) < threshold:
        return "I don't have information about that."
    
    return generate(docs, query)
```

### Q5: What is hybrid search?
**Answer:** Combines semantic (embeddings) and keyword (BM25) search. Semantic catches meaning/synonyms, keyword catches exact terms. Usually weighted: 70% semantic, 30% keyword.

### Q6: How do you evaluate RAG?
**Answer:** Retrieval: Precision@K, Recall@K, MRR. Generation: Faithfulness, relevance. Tools: RAGAS, LLM-as-judge.

---

## 💻 Simple RAG Implementation

```python
from openai import OpenAI
import numpy as np

client = OpenAI()

class SimpleRAG:
    def __init__(self):
        self.documents = []
        self.embeddings = []
    
    def add_document(self, text):
        embedding = self._embed(text)
        self.documents.append(text)
        self.embeddings.append(embedding)
    
    def _embed(self, text):
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return response.data[0].embedding
    
    def search(self, query, k=3):
        query_emb = self._embed(query)
        
        # Calculate similarities
        similarities = []
        for i, doc_emb in enumerate(self.embeddings):
            sim = np.dot(query_emb, doc_emb) / (
                np.linalg.norm(query_emb) * np.linalg.norm(doc_emb)
            )
            similarities.append((sim, i))
        
        # Return top k
        similarities.sort(reverse=True)
        return [self.documents[i] for _, i in similarities[:k]]
    
    def query(self, question):
        # Retrieve
        docs = self.search(question, k=3)
        context = "\n\n".join(docs)
        
        # Generate
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": f"Answer based on:\n{context}"},
                {"role": "user", "content": question}
            ]
        )
        return response.choices[0].message.content
```

---

## ✅ Checklist

- [ ] Understand RAG pipeline
- [ ] Implement embeddings
- [ ] Choose chunking strategy
- [ ] Set up vector database
- [ ] Implement hybrid search
- [ ] Add reranking
- [ ] Handle edge cases
- [ ] Evaluate with metrics
