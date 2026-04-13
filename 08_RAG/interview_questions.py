"""
RAG (Retrieval Augmented Generation) - Interview Questions & Answers
=====================================================================

30 questions covering RAG architecture, implementation, and best practices.
"""

RAG_INTERVIEW_QA = """
================================================================================
RAG FUNDAMENTALS - Interview Questions
================================================================================

Q1: What is RAG?
--------------------------------------------------------------------------------
A: RAG = Retrieval Augmented Generation

   Combines information retrieval with text generation:
   1. Retrieve relevant documents from knowledge base
   2. Include documents in prompt context
   3. Generate answer grounded in retrieved information
   
   Benefits:
   - Reduces hallucination
   - Provides up-to-date information
   - Enables domain-specific knowledge
   - Sources are citable/verifiable

================================================================================

Q2: Why use RAG instead of just fine-tuning?
--------------------------------------------------------------------------------
A: 
   | Aspect           | RAG                    | Fine-tuning            |
   |------------------|------------------------|------------------------|
   | Knowledge update | Add/update documents   | Retrain model          |
   | Cost             | Lower (no training)    | Higher (compute)       |
   | Sources          | Citable                | Baked into weights     |
   | Accuracy         | Grounded in docs       | May hallucinate        |
   | Latency          | Higher (retrieval)     | Lower                  |
   
   RAG when:
   - Knowledge changes frequently
   - Need citations
   - Want to reduce hallucination
   
   Fine-tuning when:
   - Need specific behavior/style
   - Domain-specific language
   - Lower latency required

================================================================================

Q3: What are embeddings and why are they important for RAG?
--------------------------------------------------------------------------------
A: Embeddings are dense vector representations of text.

   Purpose:
   - Enable semantic similarity search
   - Same concept → similar vectors
   
   Example:
   "dog" → [0.2, -0.5, 0.8, ...]
   "puppy" → [0.21, -0.48, 0.79, ...]  (similar!)
   
   Common models:
   - OpenAI text-embedding-3-small (1536 dims)
   - Sentence Transformers (384-768 dims)
   - Cohere embed-v3 (1024 dims)
   
   In RAG: Match query embedding to document embeddings.

================================================================================

Q4: What is a vector database?
--------------------------------------------------------------------------------
A: Database optimized for storing and searching embeddings.

   Features:
   - Efficient similarity search (ANN algorithms)
   - Stores vectors + metadata
   - Scales to millions/billions of vectors
   
   Popular options:
   - Pinecone (managed, easy)
   - Weaviate (open source)
   - ChromaDB (lightweight, local)
   - Qdrant (open source, fast)
   - Milvus (enterprise)
   - pgvector (PostgreSQL extension)
   
   Operations:
   - Insert vectors
   - Search by similarity
   - Filter by metadata

================================================================================

Q5: What is the RAG pipeline?
--------------------------------------------------------------------------------
A: Two phases:

   INDEXING (offline):
   1. Load documents
   2. Split into chunks
   3. Generate embeddings
   4. Store in vector database
   
   QUERYING (runtime):
   1. Embed user query
   2. Search vector DB for similar chunks
   3. Retrieve top-k relevant chunks
   4. Build prompt with context
   5. Generate response with LLM
   
   ```
   User Query → Embed → Search → Top-K Chunks → Prompt → LLM → Response
                         ↑
                    Vector DB
   ```

================================================================================

Q6: What is chunking and why does it matter?
--------------------------------------------------------------------------------
A: Splitting documents into smaller pieces for embedding.

   Why chunk:
   - Embeddings have token limits
   - Smaller chunks = more precise retrieval
   - Fit more relevant content in context
   
   Strategies:
   1. Fixed size (500-1000 chars)
   2. Sentence-based
   3. Paragraph-based
   4. Semantic (by topic)
   5. Recursive (try larger, fall back to smaller)
   
   Considerations:
   - Chunk size: Smaller = precise, larger = more context
   - Overlap: Maintain context across boundaries
   - Document structure: Respect sections/headings

================================================================================

Q7: How do you choose chunk size?
--------------------------------------------------------------------------------
A: Balance between precision and context.

   Small chunks (100-200 tokens):
   + More precise retrieval
   - May lose context
   - More chunks to store
   
   Large chunks (500-1000 tokens):
   + More context preserved
   - Less precise matching
   - May include irrelevant content
   
   Best practices:
   - Start with 500-1000 characters
   - Use 10-20% overlap
   - Consider document type
   - Experiment and evaluate
   
   Typical: 256-512 tokens with 20% overlap

================================================================================

Q8: What is cosine similarity?
--------------------------------------------------------------------------------
A: Measures angle between two vectors (how similar their direction is).

   Formula:
   cos(θ) = (A · B) / (||A|| × ||B||)
   
   Range:
   - 1: Identical direction (very similar)
   - 0: Perpendicular (unrelated)
   - -1: Opposite direction
   
   For embeddings, usually 0 to 1.
   
   Alternative metrics:
   - Euclidean distance
   - Dot product
   - Manhattan distance

================================================================================

Q9: What is semantic search vs keyword search?
--------------------------------------------------------------------------------
A: 
   KEYWORD SEARCH:
   - Match exact terms
   - TF-IDF, BM25
   - Fast and simple
   - Misses synonyms
   
   SEMANTIC SEARCH:
   - Match meaning
   - Uses embeddings
   - Finds related concepts
   - Computationally expensive
   
   HYBRID SEARCH (best of both):
   - Combine keyword + semantic
   - Weighted combination
   - Better coverage
   
   Example:
   Query: "How to fix my laptop"
   Keyword: Must contain "fix", "laptop"
   Semantic: Finds "computer repair guide"

================================================================================

Q10: How do you handle documents that don't fit in context?
--------------------------------------------------------------------------------
A: Multiple strategies:

   1. CHUNKING:
      - Split into smaller pieces
      - Retrieve only relevant chunks
   
   2. SUMMARIZATION:
      - Summarize long documents
      - Use summary as context
   
   3. HIERARCHICAL:
      - Store at different granularities
      - Retrieve appropriate level
   
   4. MAP-REDUCE:
      - Process chunks independently
      - Aggregate results
   
   5. REFINE:
      - Process iteratively
      - Build up answer

================================================================================

Q11: What is reranking?
--------------------------------------------------------------------------------
A: Second-stage ranking to improve retrieval quality.

   Process:
   1. Initial retrieval: Fast, get top-100
   2. Reranking: More expensive, reorder top-100
   3. Return: Top-k after reranking
   
   Reranking methods:
   - Cross-encoder models (more accurate but slower)
   - Cohere Rerank
   - ColBERT
   
   Why rerank:
   - Initial retrieval is approximate
   - Reranking is more accurate
   - Balance speed and quality

================================================================================

Q12: How do you evaluate RAG systems?
--------------------------------------------------------------------------------
A: 
   RETRIEVAL METRICS:
   - Precision@k: Relevant docs in top-k
   - Recall@k: Found relevant docs
   - MRR: Mean Reciprocal Rank
   - NDCG: Normalized Discounted Cumulative Gain
   
   GENERATION METRICS:
   - Faithfulness: Does answer match retrieved docs?
   - Relevance: Does answer address question?
   - Correctness: Is answer factually correct?
   
   END-TO-END:
   - Human evaluation
   - Comparison to baseline
   - A/B testing
   
   Frameworks: RAGAS, TruLens

================================================================================

Q13: What is the "lost in the middle" problem?
--------------------------------------------------------------------------------
A: LLMs perform worse on content in the middle of long contexts.

   Research shows:
   - Beginning: Good attention
   - End: Good attention
   - Middle: Often ignored
   
   Mitigations:
   - Put most relevant content at beginning/end
   - Limit context length
   - Use multiple shorter contexts
   - Summarize middle content

================================================================================

Q14: How do you handle metadata in RAG?
--------------------------------------------------------------------------------
A: Metadata enables filtering and enrichment.

   Types:
   - Document source
   - Date created/modified
   - Author
   - Category/tags
   - Page number
   
   Uses:
   - Filter search results
   - Time-based queries
   - Source attribution
   - Access control
   
   Example:
   "Find recent HR policies" →
   Filter: category="HR" AND date > 2024-01-01

================================================================================

Q15: What is query transformation?
--------------------------------------------------------------------------------
A: Modifying user query to improve retrieval.

   Techniques:
   1. Query expansion:
      - Add synonyms
      - Include related terms
   
   2. Hypothetical document:
      - Generate what answer might look like
      - Use generated text for retrieval (HyDE)
   
   3. Query decomposition:
      - Split complex queries
      - Multiple retrievals
   
   4. Query rewriting:
      - Improve clarity
      - Fix ambiguity

================================================================================

Q16: What is HyDE (Hypothetical Document Embeddings)?
--------------------------------------------------------------------------------
A: Generate hypothetical answer, use it for retrieval.

   Process:
   1. User asks question
   2. LLM generates hypothetical answer (no retrieval)
   3. Embed hypothetical answer
   4. Search with hypothetical embedding
   5. Generate final answer with retrieved docs
   
   Why it works:
   - Hypothetical answer is in same "space" as documents
   - Better semantic match
   - Especially good for questions

================================================================================

Q17: What is document parsing and preprocessing?
--------------------------------------------------------------------------------
A: Converting raw documents to clean text.

   Challenges:
   - PDF extraction
   - Table handling
   - Image/diagram OCR
   - Code blocks
   - Formatting preservation
   
   Tools:
   - Unstructured.io
   - LlamaParse
   - PyPDF
   - Textract (AWS)
   
   Preprocessing:
   - Remove boilerplate
   - Clean formatting
   - Handle special characters
   - Language detection

================================================================================

Q18: How do you handle multi-modal content in RAG?
--------------------------------------------------------------------------------
A: Images, tables, and other non-text content.

   Approaches:
   1. Image captioning:
      - Convert images to text descriptions
      - Embed descriptions
   
   2. Multi-modal embeddings:
      - CLIP, OpenCLIP
      - Joint text-image embedding space
   
   3. Table processing:
      - Convert to markdown/text
      - Structured extraction
   
   4. Vision LLMs:
      - GPT-4V, Gemini
      - Direct image understanding

================================================================================

Q19: What is a knowledge graph and how does it relate to RAG?
--------------------------------------------------------------------------------
A: Knowledge graph: Structured representation of entities and relationships.

   Graph RAG:
   - Extract entities from documents
   - Build relationships
   - Query graph + vector search
   
   Benefits:
   - Explicit relationships
   - Multi-hop reasoning
   - Better for entity queries
   
   Example:
   "Who does Alice report to?" →
   Graph: Alice -[reports_to]→ Bob → Carol

================================================================================

Q20: How do you ensure RAG answer quality?
--------------------------------------------------------------------------------
A: Multiple strategies:

   RETRIEVAL:
   - Good embeddings
   - Appropriate chunk size
   - Reranking
   - Hybrid search
   
   GENERATION:
   - Clear system prompt
   - Citation requirements
   - Confidence scoring
   
   POST-PROCESSING:
   - Fact verification
   - Source checking
   - Hallucination detection
   
   PROMPT:
   "Answer based ONLY on the context provided.
    If the answer isn't in the context, say 'I don't know.'
    Cite your sources."

================================================================================

Q21: What is the difference between dense and sparse retrieval?
--------------------------------------------------------------------------------
A: 
   DENSE RETRIEVAL:
   - Uses embeddings
   - Semantic matching
   - Fixed dimension vectors
   - Neural models
   
   SPARSE RETRIEVAL:
   - Uses term frequency
   - BM25, TF-IDF
   - Bag of words
   - Lexical matching
   
   HYBRID:
   - Combine both
   - Weight scores
   - Better coverage
   
   ```
   Score = α × dense_score + (1-α) × sparse_score
   ```

================================================================================

Q22: How do you handle updates in RAG?
--------------------------------------------------------------------------------
A: Managing changing knowledge bases.

   Strategies:
   1. Full reindex:
      - Simple but expensive
      - Good for small datasets
   
   2. Incremental updates:
      - Add/update/delete specific docs
      - Track document versions
   
   3. Time-based:
      - Expire old content
      - Weight recent content higher
   
   4. Real-time:
      - Stream updates
      - Near-instant availability

================================================================================

Q23: What is the role of context window in RAG?
--------------------------------------------------------------------------------
A: Context window limits how much retrieved content you can use.

   Considerations:
   - More context = more information but more noise
   - Less context = faster but may miss info
   - Cost: More tokens = higher cost
   
   Strategies:
   - Prioritize most relevant chunks
   - Compress/summarize if needed
   - Use models with larger context

================================================================================

Q24: How do you handle "no results" in RAG?
--------------------------------------------------------------------------------
A: When retrieval finds nothing relevant.

   Detection:
   - Similarity threshold
   - Minimum number of results
   - Confidence scoring
   
   Response strategies:
   - Admit lack of knowledge
   - Suggest alternatives
   - Fall back to general knowledge
   - Ask for clarification
   
   Prompt:
   "If no relevant context is found, respond:
    'I don't have specific information about that in my knowledge base.
    Would you like me to provide general information instead?'"

================================================================================

Q25: What is sentence window retrieval?
--------------------------------------------------------------------------------
A: Retrieve sentences but return surrounding context.

   Process:
   1. Embed individual sentences
   2. Search for matching sentences
   3. Return sentences + surrounding context
   
   Benefits:
   - Precise matching
   - Rich context in response
   - Best of both worlds
   
   Implementation:
   - Store sentence embeddings
   - Store link to full paragraph
   - Return paragraph when sentence matches

================================================================================

Q26: What are common RAG failure modes?
--------------------------------------------------------------------------------
A: 
   1. RETRIEVAL FAILURES:
      - Wrong chunks retrieved
      - Important info missed
      - Query mismatch
   
   2. GENERATION FAILURES:
      - Ignoring retrieved content
      - Hallucinating beyond content
      - Contradicting sources
   
   3. CHUNKING ISSUES:
      - Context cut off
      - Irrelevant content included
   
   4. EMBEDDING LIMITATIONS:
      - Domain mismatch
      - Rare terminology

================================================================================

Q27: How do you handle conversational RAG?
--------------------------------------------------------------------------------
A: RAG with conversation history.

   Challenges:
   - Query depends on context
   - "What about the second one?" - which one?
   
   Solutions:
   1. Query rewriting:
      - Rewrite with context
      - "second one" → "second product mentioned"
   
   2. Conversation context:
      - Include history in prompt
      - Limit history length
   
   3. Session memory:
      - Track retrieved documents
      - Reference previous answers

================================================================================

Q28: What is agentic RAG?
--------------------------------------------------------------------------------
A: RAG with agent capabilities.

   Standard RAG:
   Query → Retrieve → Generate
   
   Agentic RAG:
   Query → Plan → Retrieve → Reason → Maybe Retrieve More → Generate
   
   Capabilities:
   - Decide whether to retrieve
   - Multiple retrieval steps
   - Self-correction
   - Tool use
   
   Example:
   "Compare product A and B" →
   1. Retrieve info about A
   2. Retrieve info about B
   3. Compare and generate

================================================================================

Q29: What tools/frameworks exist for building RAG?
--------------------------------------------------------------------------------
A: 
   ORCHESTRATION:
   - LangChain
   - LlamaIndex
   - Haystack
   
   VECTOR DATABASES:
   - Pinecone
   - Weaviate
   - ChromaDB
   - Qdrant
   
   EMBEDDINGS:
   - OpenAI
   - Cohere
   - Sentence Transformers
   
   EVALUATION:
   - RAGAS
   - TruLens
   - Phoenix

================================================================================

Q30: How would you design a production RAG system?
--------------------------------------------------------------------------------
A: Key components:

   1. DOCUMENT PIPELINE:
      - Ingestion
      - Parsing
      - Chunking
      - Embedding
      - Storage
   
   2. RETRIEVAL:
      - Query processing
      - Embedding
      - Search
      - Reranking
   
   3. GENERATION:
      - Prompt construction
      - LLM call
      - Response parsing
   
   4. INFRASTRUCTURE:
      - Caching
      - Rate limiting
      - Monitoring
      - Error handling
   
   5. EVALUATION:
      - Metrics tracking
      - A/B testing
      - User feedback
   
   Best practices:
   - Start simple, iterate
   - Measure everything
   - Have fallbacks
   - Monitor for drift

================================================================================
"""

def print_qa():
    print(RAG_INTERVIEW_QA)

if __name__ == "__main__":
    print("RAG Interview Questions - 30 Q&A")
    print("Run print_qa() to see all questions")
