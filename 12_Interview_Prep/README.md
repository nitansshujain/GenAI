# Interview Preparation Center

> Complete preparation for GenAI/ML Engineer roles at FAANG and top tech companies

## Quick Stats
- **Questions**: 350+ interview Q&A
- **Coding Problems**: 70+ problems with solutions
- **System Designs**: 5 complete architectures
- **Behavioral**: 20+ STAR examples

---

## Files Overview

| File | Description | Lines |
|------|-------------|-------|
| `01_comprehensive_qa.py` | 200+ questions across all topics | 1,787 |
| `02_coding_challenges.py` | ML/AI coding problems with solutions | 900+ |
| `03_java_transition_qa.py` | Java → Python/GenAI transition | 787 |
| `04_situation_based_qa.py` | Real-world debugging scenarios | 800+ |
| `05_faang_system_design.py` | System design for AI systems | 700+ |
| `06_leetcode_ai_coding.py` | DSA + AI-specific coding | 600+ |
| `07_behavioral_faang.py` | STAR examples for FAANG | 500+ |
| `FAANG_PREP.md` | Complete FAANG prep guide | - |

---

## Study Path by Week

### Week 1-2: Python & Fundamentals
```bash
python3 ../01_Python_Fundamentals/01_basics.py
python3 ../01_Python_Fundamentals/02_oop_advanced.py
python3 ../01_Python_Fundamentals/03_async_programming.py
```

### Week 3-4: ML/AI Foundations
```bash
python3 ../05_NLP_Transformers/01_nlp_transformers_complete.py
python3 ../06_LLMs/01_llm_complete.py
python3 ../07_Prompt_Engineering/01_prompting_complete.py
```

### Week 5-6: RAG & Agents
```bash
python3 ../08_RAG/01_rag_complete.py
python3 ../10_Agents_LangGraph/01_langgraph_intro.py
python3 ../09_Workflows_Orchestration/01_workflows_complete.py
```

### Week 7-8: Interview Focus
```bash
python3 01_comprehensive_qa.py
python3 06_leetcode_ai_coding.py
python3 05_faang_system_design.py
python3 07_behavioral_faang.py
```

---

## Topic Coverage

### Python Fundamentals
- [ ] Data types, collections
- [ ] OOP, decorators, context managers
- [ ] Async/await, asyncio
- [ ] Type hints, dataclasses

### FastAPI & Backend
- [ ] REST API design
- [ ] Streaming responses (SSE, WebSocket)
- [ ] Dependency injection
- [ ] Background tasks

### Machine Learning
- [ ] NumPy, vector operations
- [ ] Softmax, cosine similarity
- [ ] Loss functions, backprop
- [ ] PyTorch basics

### NLP & Transformers
- [ ] Tokenization (BPE, WordPiece)
- [ ] Attention mechanism
- [ ] BERT vs GPT
- [ ] Embeddings

### LLMs
- [ ] Tokens, context window
- [ ] Temperature, sampling
- [ ] Function calling
- [ ] Structured output

### RAG Systems
- [ ] Document loaders
- [ ] Chunking strategies
- [ ] Vector databases
- [ ] Hybrid search, reranking

### AI Agents
- [ ] LangGraph basics
- [ ] ReAct pattern
- [ ] Multi-agent systems
- [ ] Human-in-the-loop

### Production
- [ ] Debugging, observability
- [ ] Rate limiting, caching
- [ ] Cost optimization
- [ ] Scaling patterns

---

## Top 20 Must-Know Questions

### Python
1. What is the GIL?
2. Difference between `*args` and `**kwargs`?
3. How does async/await work?
4. What are decorators?

### LLMs
5. What is temperature?
6. How does function calling work?
7. What is the context window?
8. How do you reduce hallucination?

### RAG
9. What is RAG?
10. How do you chunk documents?
11. What is hybrid search?
12. How do you evaluate RAG quality?

### Agents
13. What is the ReAct pattern?
14. How does LangGraph work?
15. What is human-in-the-loop?
16. How do you debug agents?

### Production
17. How do you handle rate limits?
18. What should you cache?
19. How do you monitor ML systems?
20. How do you handle model drift?

---

## Coding Patterns

### AI-Specific
```python
# Top-K retrieval
heapq.nlargest(k, items, key=lambda x: x.score)

# Cosine similarity
dot(a, b) / (norm(a) * norm(b))

# Softmax
exp(x - max(x)) / sum(exp(x - max(x)))

# Batch processing
for i in range(0, len(items), batch_size):
    batch = items[i:i+batch_size]
```

### Classic DSA
```python
# Two pointers
left, right = 0, len(arr) - 1

# Sliding window
for right in range(len(s)):
    # expand
    while condition:
        # shrink from left

# BFS
queue = deque([start])
while queue:
    node = queue.popleft()
```

---

## System Design Template

```
1. CLARIFY (2-3 min)
   - What are we building?
   - Scale: QPS, data size, latency requirements?

2. ESTIMATE (2-3 min)
   - Users, storage, bandwidth
   - Back-of-envelope calculations

3. HIGH-LEVEL (10 min)
   - Core components
   - Data flow diagram
   - API design

4. DEEP DIVE (15 min)
   - Pick 2-3 critical components
   - Discuss trade-offs
   - Handle failures

5. WRAP UP (5 min)
   - Scaling strategy
   - Monitoring
   - Future improvements
```

---

## Quick Commands

```bash
# Run all interview prep
cd GenAI_Complete/12_Interview_Prep

# Comprehensive Q&A
python3 01_comprehensive_qa.py

# Coding practice
python3 06_leetcode_ai_coding.py

# System design
python3 05_faang_system_design.py

# Behavioral prep
python3 07_behavioral_faang.py
```

---

**Remember: Practice explaining your thoughts out loud!**
