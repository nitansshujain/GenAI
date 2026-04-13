# FAANG Interview Preparation Guide

> Complete guide for GenAI/ML Engineer roles at top tech companies

## Interview Structure (Typical)

| Round | Duration | Focus |
|-------|----------|-------|
| Phone Screen | 45-60 min | Coding + ML basics |
| Technical 1 | 45-60 min | Data Structures & Algorithms |
| Technical 2 | 45-60 min | ML/AI System Coding |
| System Design | 45-60 min | AI System Architecture |
| Behavioral | 45-60 min | Leadership, Culture Fit |
| Hiring Manager | 30-45 min | Role fit, Team dynamics |

---

## Coding Interview (DSA)

### Must-Know Data Structures
```
1. Arrays/Lists           - Two pointers, sliding window
2. Hash Maps/Sets         - O(1) lookup, counting
3. Trees/Graphs           - BFS, DFS, traversals
4. Heaps                  - Top-K, priority queues
5. Tries                  - Autocomplete, prefix search
6. Queues/Stacks          - BFS, parsing
```

### Must-Know Algorithms
```
1. Binary Search          - O(log n) search
2. Sorting                - Merge sort, quick sort
3. BFS/DFS                - Graph traversal
4. Topological Sort       - Dependency resolution
5. Dynamic Programming    - Optimization problems
6. Sliding Window         - Substring/subarray problems
```

### AI-Specific Coding Problems
| Problem | Concept | File |
|---------|---------|------|
| LRU Cache | Embedding cache | `06_leetcode_ai_coding.py` |
| Top-K Elements | Retrieval ranking | `06_leetcode_ai_coding.py` |
| Trie/Autocomplete | Search suggestions | `06_leetcode_ai_coding.py` |
| Cosine Similarity | Vector search | `06_leetcode_ai_coding.py` |
| Softmax | Attention mechanism | `06_leetcode_ai_coding.py` |
| Batch Processing | API optimization | `06_leetcode_ai_coding.py` |

---

## System Design

### AI System Design Framework
```
1. CLARIFY (2-3 min)
   - Functional requirements
   - Scale (QPS, data size, latency)
   - Constraints

2. ESTIMATE (2-3 min)
   - Back-of-envelope calculations
   - Storage, bandwidth, compute

3. HIGH-LEVEL DESIGN (10 min)
   - Core components
   - Data flow
   - APIs

4. DEEP DIVE (15 min)
   - 2-3 critical components
   - Trade-offs
   - Failure handling

5. WRAP UP (5 min)
   - Scaling considerations
   - Monitoring
   - Future improvements
```

### Common AI System Design Questions
| Question | Key Components | File |
|----------|---------------|------|
| Design RAG for 100M docs | Vector DB, Sharding, Caching | `05_faang_system_design.py` |
| Design real-time chatbot | WebSocket, Streaming, Safety | `05_faang_system_design.py` |
| Design ML serving platform | Model registry, A/B testing | `05_faang_system_design.py` |
| Design recommendation system | Two-tower, Feature store | `05_faang_system_design.py` |

### Key Trade-offs to Discuss
```
- Latency vs Accuracy
- Cost vs Performance  
- Batch vs Real-time
- Consistency vs Availability
- Self-hosted vs Managed
- Simple vs Complex (start simple!)
```

---

## ML/AI Deep Dive

### Core Concepts to Master
```
LLMs:
- Tokenization (BPE, WordPiece)
- Attention mechanism
- Context window
- Temperature, Top-p
- Function calling

RAG:
- Chunking strategies
- Embedding models
- Vector databases
- Hybrid search
- Reranking

Agents:
- ReAct pattern
- Tool calling
- State management
- Human-in-the-loop

Production:
- Model serving
- Monitoring & drift
- A/B testing
- Cost optimization
```

### Questions You Must Answer
```
1. How do you evaluate RAG quality?
   → Retrieval (Precision@K, MRR) + Generation (Faithfulness, Relevancy)

2. How do you handle hallucination?
   → Grounding, temperature, guardrails, verification

3. How do you optimize LLM costs?
   → Caching, model selection, batching, prompt optimization

4. How do you deploy ML models?
   → Containerization, A/B testing, monitoring, rollback

5. How do you handle data drift?
   → Distribution monitoring, automated retraining, alerts
```

---

## Behavioral Interview

### STAR Format
```
S - Situation: Context and background
T - Task: Your specific responsibility  
A - Action: What YOU did (be specific)
R - Result: Quantifiable outcome
```

### Amazon Leadership Principles (Most Common)
```
1. Customer Obsession    - Put customer first
2. Ownership            - Long-term thinking
3. Invent and Simplify  - Innovation
4. Dive Deep            - Technical depth
5. Bias for Action      - Speed
```

### Must-Have Stories
```
1. Deployed ML model to production
2. Debugged production issue
3. Learned new technology quickly
4. Disagreed with technical decision
5. Failed project and lessons learned
6. Mentored someone
7. Handled ambiguity
```

---

## Week-by-Week Prep Plan

### Week 1-2: Fundamentals
```
- [ ] Python advanced (async, decorators)
- [ ] Data structures review
- [ ] 20 LeetCode medium problems
- [ ] Review ML basics
```

### Week 3-4: AI/ML Deep Dive
```
- [ ] Transformers & attention
- [ ] LLM APIs and prompting
- [ ] RAG complete pipeline
- [ ] Vector databases
```

### Week 5-6: System Design
```
- [ ] Study 5 AI system designs
- [ ] Practice explaining on whiteboard
- [ ] Learn scaling patterns
- [ ] Cost/latency trade-offs
```

### Week 7-8: Behavioral & Mock
```
- [ ] Prepare 10 STAR stories
- [ ] Practice with peers
- [ ] Full mock interviews
- [ ] Review weak areas
```

---

## Day Before Interview

### Checklist
```
- [ ] Review your projects/resume
- [ ] Prepare questions for interviewer
- [ ] Test your setup (camera, mic, IDE)
- [ ] Get good sleep
- [ ] Have water ready
```

### Quick Review Topics
```
- [ ] Big-O complexity
- [ ] Common patterns (two pointers, sliding window)
- [ ] RAG components
- [ ] System design framework
- [ ] Your STAR stories
```

---

## Resources

### In This Repo
| File | Content |
|------|---------|
| `01_comprehensive_qa.py` | 200+ interview questions |
| `02_coding_challenges.py` | 50+ coding problems |
| `04_situation_based_qa.py` | Real-world scenarios |
| `05_faang_system_design.py` | System design problems |
| `06_leetcode_ai_coding.py` | DSA + AI coding |
| `07_behavioral_faang.py` | Behavioral questions |

### External Resources
```
- LeetCode (focus on Medium)
- System Design Primer (GitHub)
- Designing Data-Intensive Applications (book)
- LangChain/LangGraph documentation
- OpenAI API documentation
```

---

**Good luck! You've got this! 🚀**
