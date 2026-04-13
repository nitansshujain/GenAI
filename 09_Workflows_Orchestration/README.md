# Workflows & Orchestration

From the Agentic AI Roadmap - Phases 4 & 5

"Now you stop building 'chatbots'. You start building 'systems'."

## Key Concepts

### Prompt Chaining
Sequential steps: output of one → input of next

```
Input → Step1 → Output1 → Step2 → Output2 → Final

Example: Research Pipeline
Query → Extract Facts → Analyze → Summarize → Format
```

```python
class PromptChain:
    def run(self, input_text):
        for step in self.steps:
            input_text = step.execute(input_text)
        return input_text
```

### Routers (Conditional Branching)
```
Input → Classifier → Route1 (if category A)
                   → Route2 (if category B)
                   → Route3 (if category C)
```

```python
def route_query(query: str) -> str:
    category = classifier.classify(query)
    
    if category == "billing":
        return billing_handler(query)
    elif category == "technical":
        return tech_handler(query)
    else:
        return general_handler(query)
```

### Parallelization (Fan-out / Fan-in)
```
            ┌→ Task1 ─┐
Input → ────┼→ Task2 ─┼→ Combine → Output
            └→ Task3 ─┘
```

```python
async def parallel_analysis(text, perspectives):
    tasks = [analyze(text, p) for p in perspectives]
    results = await asyncio.gather(*tasks)
    return combine_results(results)
```

### Orchestrator-Worker Pattern
```
User Request → [Orchestrator]
                    │
         ┌─────────┼─────────┐
         ▼         ▼         ▼
    [Researcher] [Writer] [Editor]
         │         │         │
         └─────────┼─────────┘
                   ▼
              Final Output
```

### Multi-Agent Blog Generator
```python
class BlogPipeline:
    agents = [PlannerAgent(), WriterAgent(), EditorAgent()]
    
    def generate(self, topic):
        data = {"topic": topic}
        for agent in self.agents:
            data.update(agent.process(data))
        return data["final_content"]
```

## Top Interview Questions

### Q1: What is prompt chaining?
Sequential processing where output becomes input to next step.
Benefits: Focused steps, easier debugging, different models per step.

### Q2: When to use chaining vs single prompt?
Chaining: Complex multi-step tasks, need intermediate validation.
Single: Simple tasks, latency-critical, when context matters.

### Q3: Explain fan-out/fan-in pattern.
Split work into parallel tasks (fan-out), run concurrently, combine results (fan-in).

### Q4: What is orchestrator-worker pattern?
Central orchestrator decomposes tasks, delegates to specialized workers, combines results.

### Q5: When NOT to use multi-agent?
- Simple tasks (over-engineering)
- Latency-critical applications
- Cost-sensitive scenarios (more LLM calls)

### Q6: How to optimize workflow latency?
1. Parallelize independent steps
2. Cache intermediate results
3. Use smaller models for classification
4. Stream responses

### Q7: How do agents communicate?
- Shared state
- Message passing
- Tool calls between agents
- Orchestrator coordination
