"""
================================================================================
WORKFLOWS & ORCHESTRATION - Interview Questions
================================================================================
"""

print("=" * 70)
print("WORKFLOWS & ORCHESTRATION - INTERVIEW QUESTIONS")
print("=" * 70)

QUESTIONS = """

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1: What is prompt chaining and when should you use it?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Prompt chaining is sequential processing where the output of one LLM call
becomes the input to the next.

Pattern:
  Input → Step1 → Output1 → Step2 → Output2 → Final

When to use:
- Complex multi-step tasks (research → analyze → summarize)
- When you need to validate intermediate results
- Different models suited for different steps
- Debugging is easier (inspect each step)

When NOT to use:
- Simple tasks (adds latency)
- When full context is needed (context loss between steps)
- Latency-critical applications

Example:
  Research Pipeline: Search → Extract Facts → Analyze → Format Report

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q2: Explain the router pattern in LLM applications.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
A router classifies input and routes to different processing paths.

Pattern:
  Input → Classifier → Route A (if condition)
                     → Route B (if condition)
                     → Route C (default)

Implementation:
```python
def route_query(query: str) -> str:
    category = llm.classify(query)  # or rule-based
    
    handlers = {
        "billing": billing_handler,
        "technical": tech_handler,
        "general": general_handler
    }
    
    return handlers.get(category, default_handler)(query)
```

Use cases:
- Customer support (route to billing/tech/sales)
- Document processing (route by type)
- Query complexity (simple → cache, complex → full pipeline)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q3: What is the fan-out/fan-in pattern?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Split work into parallel tasks (fan-out), execute concurrently, 
combine results (fan-in).

Pattern:
            ┌→ Task1 ─┐
  Input → ──┼→ Task2 ─┼→ Combine → Output
            └→ Task3 ─┘

Implementation:
```python
async def parallel_process(input_data):
    # Fan-out
    tasks = [
        analyze_sentiment(input_data),
        extract_entities(input_data),
        summarize(input_data)
    ]
    
    # Execute in parallel
    results = await asyncio.gather(*tasks)
    
    # Fan-in
    return combine_results(results)
```

Benefits:
- Latency reduction (parallel vs sequential)
- Independent tasks run simultaneously
- Resource efficient

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q4: Explain the orchestrator-worker pattern.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
A central orchestrator decomposes tasks and delegates to specialized workers.

Pattern:
  User Request → [Orchestrator]
                      │
           ┌─────────┼─────────┐
           ▼         ▼         ▼
      [Worker1] [Worker2] [Worker3]
           │         │         │
           └─────────┼─────────┘
                     ▼
                [Orchestrator] → Final Output

Components:
1. Orchestrator: Breaks down task, coordinates
2. Workers: Specialized agents (researcher, writer, editor)
3. Combiner: Merges worker outputs

Example (Blog Generator):
- Planner: Creates outline
- Writer: Writes sections
- Editor: Reviews and polishes

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q5: How do you handle failures in multi-step workflows?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Strategies:

1. RETRY WITH BACKOFF:
   - Retry failed step with exponential delay
   - Set max retry limit

2. CHECKPOINT STATE:
   - Save state after each successful step
   - Resume from checkpoint on failure

3. FALLBACK PATHS:
   - Alternative processing if primary fails
   - Graceful degradation

4. CIRCUIT BREAKER:
   - Stop retrying after threshold
   - Prevent cascade failures

5. COMPENSATION (Saga Pattern):
   - Undo completed steps if later step fails
   - Maintain consistency

Example:
```python
def workflow_with_checkpoints(input_data):
    state = load_checkpoint() or {}
    
    try:
        if "step1" not in state:
            state["step1"] = step1(input_data)
            save_checkpoint(state)
        
        if "step2" not in state:
            state["step2"] = step2(state["step1"])
            save_checkpoint(state)
        
        return step3(state["step2"])
    except Exception as e:
        handle_failure(state, e)
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q6: When should you NOT use multi-agent systems?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Avoid multi-agent when:

1. SIMPLE TASKS:
   - Single prompt can handle it
   - Over-engineering adds complexity

2. LATENCY-CRITICAL:
   - Multiple LLM calls add latency
   - Each agent interaction has overhead

3. COST-SENSITIVE:
   - More agents = more API calls = higher cost
   - Single well-crafted prompt may suffice

4. TIGHT COUPLING:
   - When tasks can't be cleanly separated
   - Shared context required throughout

5. DEBUGGING DIFFICULTY:
   - Harder to trace issues across agents
   - Increased complexity

Rule of thumb: Start simple, add complexity only when needed.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q7: How do agents communicate in multi-agent systems?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Communication patterns:

1. SHARED STATE (LangGraph):
   - All agents read/write to common state
   - State passed between nodes
   - Example: TypedDict with messages, data

2. MESSAGE PASSING:
   - Agents send messages to each other
   - Queue-based communication
   - Example: Agent A → Queue → Agent B

3. TOOL CALLS:
   - Agent calls another agent as a tool
   - Structured input/output

4. ORCHESTRATOR COORDINATION:
   - Central orchestrator manages all communication
   - Workers report to orchestrator

5. BLACKBOARD PATTERN:
   - Shared knowledge base
   - Agents post findings, read others' findings

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q8: What is the supervisor pattern in multi-agent?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
A supervisor agent manages and coordinates worker agents.

Pattern:
              [Supervisor]
                   │
        ┌─────────┼─────────┐
        ▼         ▼         ▼
    [Agent A] [Agent B] [Agent C]

Supervisor responsibilities:
- Decide which agent to call next
- Evaluate agent outputs
- Determine when task is complete
- Handle errors and retries

Implementation:
```python
def supervisor(state):
    # Decide next agent
    if needs_research(state):
        return "researcher"
    elif needs_writing(state):
        return "writer"
    elif needs_review(state):
        return "reviewer"
    else:
        return "END"
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q9: How do you optimize latency in LLM workflows?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Strategies:

1. PARALLELIZE:
   - Run independent steps concurrently
   - Use asyncio.gather for parallel calls

2. CACHE:
   - Cache embeddings, common responses
   - Semantic caching for similar queries

3. SMALLER MODELS:
   - Use GPT-3.5 for classification
   - GPT-4 only for complex reasoning

4. STREAMING:
   - Stream responses for better perceived latency
   - Process chunks as they arrive

5. REDUCE CONTEXT:
   - Shorter prompts
   - Summarize history instead of full context

6. BATCH:
   - Combine multiple requests
   - Reduce API call overhead

7. EARLY EXIT:
   - Stop when answer found
   - Skip unnecessary steps

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q10: Design a document analysis workflow.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Pipeline design:

```
Document → [Loader] → [Chunker] → [Analyzer] → [Aggregator] → Report
               │           │           │             │
               ▼           ▼           ▼             ▼
           Raw text    Chunks    Chunk results   Final report

With parallelization:
                    ┌→ Analyze Chunk 1 ─┐
Document → Chunk → ─┼→ Analyze Chunk 2 ─┼→ Aggregate → Report
                    └→ Analyze Chunk 3 ─┘
```

Implementation:
```python
class DocumentAnalyzer:
    async def analyze(self, doc_path: str) -> Report:
        # Load
        text = loader.load(doc_path)
        
        # Chunk
        chunks = chunker.split(text)
        
        # Parallel analysis
        analyses = await asyncio.gather(*[
            self.analyze_chunk(chunk) 
            for chunk in chunks
        ])
        
        # Aggregate
        return self.aggregate(analyses)
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q11: What is the debate pattern in multi-agent systems?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Multiple agents argue different perspectives, then synthesize the best answer.

Pattern:
  Question → [Agent A: Pro] ─┐
           → [Agent B: Con] ─┼→ [Synthesizer] → Final Answer
           → [Agent C: Alt] ─┘

Benefits:
- Considers multiple viewpoints
- Reduces bias
- Better reasoning through argumentation

Example:
```python
def debate(question: str) -> str:
    pro_argument = agent_pro.argue(question)
    con_argument = agent_con.argue(question)
    
    synthesis = synthesizer.combine(
        question, pro_argument, con_argument
    )
    
    return synthesis
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q12: How do you test multi-agent workflows?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Testing strategies:

1. UNIT TEST EACH AGENT:
   - Test individual agents in isolation
   - Mock LLM responses

2. INTEGRATION TESTS:
   - Test agent interactions
   - Use mock LLMs for determinism

3. END-TO-END TESTS:
   - Full pipeline with real LLMs
   - Use evaluation datasets

4. GOLDEN TESTS:
   - Compare against known good outputs
   - Detect regressions

5. PROPERTY-BASED:
   - Test invariants (output format, etc.)
   - Fuzz testing with varied inputs

Example:
```python
def test_orchestrator():
    # Mock workers
    mock_researcher = Mock(return_value="Research result")
    mock_writer = Mock(return_value="Written content")
    
    orchestrator = Orchestrator(
        researcher=mock_researcher,
        writer=mock_writer
    )
    
    result = orchestrator.run("Topic")
    
    mock_researcher.assert_called_once()
    mock_writer.assert_called_once()
    assert "Written content" in result
```
"""

print(QUESTIONS)

print("\n" + "=" * 70)
print("✅ 12 WORKFLOWS & ORCHESTRATION INTERVIEW QUESTIONS COVERED!")
print("=" * 70)
