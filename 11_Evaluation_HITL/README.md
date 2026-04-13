# Evaluation & Human-in-the-Loop

From the Agentic AI Roadmap - Phases 6 & 7

"This is where 90% people stop. You must NOT."

## Key Concepts

### LLM as Judge
Use an LLM to evaluate outputs from another LLM.

```python
def evaluate_response(query, response, context):
    """Score response on relevance, accuracy, helpfulness."""
    prompt = f"""
    Evaluate this response (1-5 for each):
    
    Query: {query}
    Response: {response}
    Context: {context}
    
    Criteria: relevance, accuracy, helpfulness
    Return JSON with scores and reasoning.
    """
    return llm.evaluate(prompt)
```

### Scoring Types
```
1. BINARY: Pass/Fail
2. LIKERT: 1-5 scale
3. RUBRIC: Multiple criteria
4. COMPARATIVE: A vs B ranking
```

### Hallucination Detection
```python
def check_faithfulness(response, context):
    """Check if response is supported by context."""
    claims = extract_claims(response)
    
    for claim in claims:
        if claim not in context:
            return {"hallucination": True, "claim": claim}
    
    return {"hallucination": False}
```

### Self-Reflection Loop
```
Generate → Evaluate → If low score → Reflect → Regenerate
```

```python
def self_reflect(query, max_iterations=3, threshold=4.0):
    for i in range(max_iterations):
        response = generate(query)
        score = evaluate(response)
        
        if score >= threshold:
            return response
        
        feedback = reflect_on_weakness(response, score)
        query = f"{query}\n\nFeedback: {feedback}"
    
    return response
```

### Human-in-the-Loop (HITL)
```python
class HITLWorkflow:
    def request_approval(self, content, action):
        """Pause for human review."""
        task = HumanReviewTask(content=content, action=action)
        self.pending_reviews.append(task)
        # Wait for human input
        return task
    
    def submit_review(self, task_id, approved, feedback=None):
        """Human submits decision."""
        task = self.get_task(task_id)
        task.status = "approved" if approved else "rejected"
        task.feedback = feedback
```

### Confidence-Based Escalation
```python
def should_escalate(confidence, risk_level):
    """Route to human if uncertain or high-risk."""
    if confidence < 0.7:
        return True, "Low confidence"
    if risk_level > 0.5:
        return True, "High risk"
    return False, None
```

## Top Interview Questions

### Q1: How do you evaluate LLM outputs?
Use LLM-as-judge with criteria (relevance, accuracy, helpfulness).
Score on scale (1-5) or binary (pass/fail).

### Q2: What are hallucination types?
- Factual errors
- Fabrication
- Contradiction with context
- Irrelevance

### Q3: How do you detect hallucination?
Faithfulness check against context, consistency across generations, fact verification.

### Q4: What is self-reflection pattern?
Generate → Evaluate → If low score, reflect and regenerate.
Loop until threshold or max iterations.

### Q5: When to use HITL?
- High-stakes decisions (financial, medical)
- Sensitive operations (delete, send)
- Quality control requirements

### Q6: How to implement HITL in LangGraph?
Use `interrupt_before`/`interrupt_after` on nodes.
Checkpoint state, wait for human input, resume.

### Q7: What is confidence-based escalation?
Route to human when model confidence is low or risk is high.
Set thresholds, assess each response, escalate automatically.

### Q8: How to build self-improving RAG?
1. Evaluate retrieval quality
2. Re-retrieve if poor
3. Evaluate response faithfulness
4. Regenerate if hallucination detected
5. Log and learn from failures
