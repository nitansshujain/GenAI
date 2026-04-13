"""
================================================================================
EVALUATION & HUMAN-IN-THE-LOOP - Interview Questions
================================================================================
"""

print("=" * 70)
print("EVALUATION & HITL - INTERVIEW QUESTIONS")
print("=" * 70)

QUESTIONS = """

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1: What is LLM-as-a-Judge and how does it work?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Using an LLM to evaluate outputs from another LLM.

How it works:
1. Define evaluation criteria (relevance, accuracy, helpfulness)
2. Provide context: query, response, (optional) reference answer
3. Ask judge LLM to score on defined criteria
4. Parse structured output (scores, reasoning)

Example prompt:
```
Evaluate this response on a scale of 1-5:

Query: {query}
Response: {response}

Criteria:
- Relevance: Does it answer the question?
- Accuracy: Is the information correct?
- Helpfulness: Is it useful?

Return JSON: {"relevance": X, "accuracy": X, "helpfulness": X, "reasoning": "..."}
```

Best practices:
- Use stronger model as judge (GPT-4 to judge GPT-3.5)
- Provide clear rubric
- Include reasoning for transparency

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q2: What are the types of evaluation scoring?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
1. BINARY (Pass/Fail):
   - Simple yes/no evaluation
   - Good for: Format validation, factual correctness

2. LIKERT SCALE (1-5):
   - Ordinal scoring
   - Good for: Quality assessment, user satisfaction

3. RUBRIC-BASED:
   - Multiple criteria with weights
   - Overall = w1*c1 + w2*c2 + ...
   - Good for: Comprehensive evaluation

4. COMPARATIVE (A vs B):
   - Which response is better?
   - Good for: A/B testing prompts, model comparison

5. CONTINUOUS (0-1):
   - Probability/confidence score
   - Good for: Thresholding decisions

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q3: What are the types of hallucination and how do you detect them?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Types:
1. FACTUAL ERROR: Wrong facts ("Paris is in Germany")
2. FABRICATION: Made-up information ("The 2025 study showed...")
3. CONTRADICTION: Conflicts with provided context
4. IRRELEVANCE: Off-topic responses

Detection methods:

1. FAITHFULNESS CHECK:
   - Compare response claims against source context
   - Each claim must be supported by context

2. CONSISTENCY CHECK:
   - Generate multiple responses
   - Check if they agree

3. ENTAILMENT:
   - Does context entail the response?
   - Use NLI model

4. FACT VERIFICATION:
   - Check against knowledge base
   - External API verification

Implementation:
```python
def check_faithfulness(response, context):
    claims = extract_claims(response)
    
    for claim in claims:
        if not is_supported_by_context(claim, context):
            return {"hallucination": True, "claim": claim}
    
    return {"hallucination": False}
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q4: How do you evaluate RAG systems?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Evaluate separately: Retrieval + Generation

RETRIEVAL METRICS:
- Precision@K: Relevant docs in top K / K
- Recall@K: Relevant docs retrieved / Total relevant
- MRR (Mean Reciprocal Rank): 1/rank of first relevant doc
- NDCG: Considers position and relevance grade

GENERATION METRICS:
- Faithfulness: Response grounded in retrieved docs?
- Relevancy: Does response answer the question?
- Groundedness: Are claims supported by sources?

END-TO-END:
- Answer correctness: Does final answer match ground truth?
- RAGAS framework: Combines multiple metrics

Example evaluation:
```python
def evaluate_rag(query, retrieved_docs, response, ground_truth):
    return {
        "retrieval": {
            "precision_at_5": precision_at_k(retrieved_docs, relevant_docs, 5),
            "mrr": mean_reciprocal_rank(retrieved_docs, relevant_docs)
        },
        "generation": {
            "faithfulness": check_faithfulness(response, retrieved_docs),
            "answer_correctness": compare(response, ground_truth)
        }
    }
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q5: What is the self-reflection pattern?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Agent evaluates its own output and improves iteratively.

Loop:
1. Generate response
2. Evaluate response (self or separate LLM)
3. If score < threshold → reflect on weaknesses
4. Regenerate with feedback
5. Repeat until satisfactory or max iterations

Implementation:
```python
def self_reflect(query, max_iter=3, threshold=4.0):
    feedback = None
    
    for i in range(max_iter):
        response = generate(query, feedback)
        score = evaluate(response)
        
        if score >= threshold:
            return response
        
        feedback = reflect(response, score)
        # "Score was 3.5. Needs more detail on X..."
    
    return response  # Best effort
```

Benefits:
- Improved quality without human intervention
- Catches errors before output
- Self-correcting behavior

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q6: When should you use Human-in-the-Loop (HITL)?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Use HITL when:

1. HIGH-STAKES DECISIONS:
   - Financial transactions
   - Medical recommendations
   - Legal advice
   - Anything with significant consequences

2. SENSITIVE OPERATIONS:
   - Deleting data
   - Sending external communications
   - Modifying production systems

3. LOW CONFIDENCE:
   - Model is uncertain
   - Edge cases
   - Out-of-distribution inputs

4. QUALITY CONTROL:
   - Initial deployment (build trust)
   - Audit trail requirements
   - Regulated industries

5. LEARNING FROM FEEDBACK:
   - RLHF (Reinforcement Learning from Human Feedback)
   - Improving over time

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q7: How do you implement HITL in LangGraph?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
LangGraph provides interrupt_before and interrupt_after for pausing.

Implementation:
```python
from langgraph.graph import StateGraph

# Define state
class State(TypedDict):
    messages: list
    pending_approval: bool
    human_feedback: Optional[str]

# Build graph
graph = StateGraph(State)

graph.add_node("generate", generate_response)
graph.add_node("human_review", human_review)
graph.add_node("finalize", finalize)

# Add interrupt before human review
graph.add_edge("generate", "human_review")

# Compile with interrupt
app = graph.compile(
    interrupt_before=["human_review"],
    checkpointer=MemorySaver()
)

# Run until interrupt
result = app.invoke(input_state, config)
# State is checkpointed

# Human provides feedback
app.update_state(config, {"human_feedback": "Approved"})

# Resume
final = app.invoke(None, config)
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q8: What is confidence-based escalation?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Route to human when model confidence is low or risk is high.

Implementation:
```python
def should_escalate(response, confidence, risk_level):
    # Low confidence → human review
    if confidence < 0.7:
        return True, "Low confidence"
    
    # High risk → human approval
    if risk_level > 0.5:
        return True, "High risk action"
    
    # Ambiguous → clarification
    if is_ambiguous(response):
        return True, "Ambiguous query"
    
    return False, None

def process_query(query):
    response, confidence = model.generate(query)
    risk = assess_risk(response)
    
    needs_human, reason = should_escalate(response, confidence, risk)
    
    if needs_human:
        return queue_for_human_review(query, response, reason)
    
    return response
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q9: How do you handle rejected responses in HITL?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Process:
1. LOG REJECTION:
   - Store query, response, rejection reason
   - Track patterns

2. REGENERATE:
   - Use human feedback as guidance
   - Modify prompt based on feedback

3. ALTERNATIVE PATHS:
   - Try different approach
   - Escalate to senior reviewer

4. LEARN FROM FAILURES:
   - Analyze rejection patterns
   - Improve prompts/models
   - Update guidelines

Implementation:
```python
def handle_rejection(task_id, feedback):
    # Log for analysis
    log_rejection(task_id, feedback)
    
    # Get original context
    context = get_task_context(task_id)
    
    # Regenerate with feedback
    improved_prompt = f'''
    Previous attempt was rejected.
    Feedback: {feedback}
    
    Original query: {context.query}
    
    Please address the feedback and try again.
    '''
    
    new_response = model.generate(improved_prompt)
    
    # Queue for re-review
    return queue_for_review(task_id, new_response)
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q10: What is comparative evaluation (A/B testing)?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Compare two outputs side-by-side, pick the better one.

Use cases:
- Prompt optimization
- Model comparison
- Feature testing

Methods:
1. LLM-AS-JUDGE:
   ```
   Which response is better?
   A: {response_a}
   B: {response_b}
   
   Winner: A or B
   Reason: ...
   ```

2. HUMAN EVALUATION:
   - Blind comparison
   - Multiple annotators
   - Inter-annotator agreement

3. ELO RATING:
   - Track win/loss across many comparisons
   - Relative ranking emerges

Implementation:
```python
def pairwise_comparison(query, response_a, response_b):
    prompt = f'''
    Query: {query}
    
    Response A: {response_a}
    Response B: {response_b}
    
    Which response is better? Return JSON:
    {{"winner": "A" or "B", "reason": "..."}}
    '''
    
    result = judge_llm.generate(prompt)
    return json.loads(result)
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q11: How do you build a self-improving RAG system?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Corrective RAG with evaluation and retry:

```
Query → Retrieve → Grade Docs → [Good?] → Generate → Grade Response → Output
                        │                      │
                        ▼                      ▼
                    [No] → Re-retrieve    [Bad] → Regenerate
```

Implementation:
```python
class SelfImprovingRAG:
    def query(self, question):
        # Retrieve
        docs = self.retriever.search(question)
        
        # Grade retrieval
        if not self.grade_retrieval(question, docs):
            docs = self.re_retrieve(question)  # Try different strategy
        
        # Generate
        response = self.generate(question, docs)
        
        # Grade response
        if not self.grade_response(question, response, docs):
            # Reflect and regenerate
            feedback = self.reflect(response)
            response = self.generate(question, docs, feedback)
        
        return response
    
    def grade_retrieval(self, question, docs):
        relevant = sum(1 for d in docs if self.is_relevant(question, d))
        return relevant >= 2  # At least 2 relevant docs
    
    def grade_response(self, question, response, docs):
        faithfulness = self.check_faithfulness(response, docs)
        return faithfulness > 0.8
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q12: What are the challenges of LLM evaluation?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Challenges:

1. SUBJECTIVITY:
   - "Good" response is subjective
   - Different users have different standards

2. NO GROUND TRUTH:
   - Open-ended tasks have no single correct answer
   - Hard to measure "correctness"

3. POSITION BIAS:
   - LLM judges favor first/last option
   - Need randomization

4. SELF-PREFERENCE:
   - Models prefer their own outputs
   - Use different model as judge

5. LENGTH BIAS:
   - Longer responses often rated higher
   - Control for length in evaluation

6. COST:
   - LLM-as-judge is expensive at scale
   - Human evaluation is slow and costly

7. CONSISTENCY:
   - Same input may get different scores
   - Use multiple runs, aggregate

Mitigations:
- Clear rubrics
- Multiple evaluators
- Randomize order
- Control for confounders
- Use reference answers when possible
"""

print(QUESTIONS)

print("\n" + "=" * 70)
print("✅ 12 EVALUATION & HITL INTERVIEW QUESTIONS COVERED!")
print("=" * 70)
