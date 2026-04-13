"""
================================================================================
WORKFLOWS & ORCHESTRATION - Complete Guide
================================================================================

From the Agentic AI Roadmap:
- Phase 4: Workflows (Prompt Chaining, Routers, Parallelization)
- Phase 5: Orchestrators (Multi-Agent Systems)

"Now you stop building 'chatbots'. You start building 'systems'."
"""

print("=" * 70)
print("WORKFLOWS & ORCHESTRATION - Complete Guide")
print("=" * 70)

import json
import asyncio
from dataclasses import dataclass
from typing import List, Dict, Any, Optional, Callable
from enum import Enum
import time


# =============================================================================
# SECTION 1: PROMPT CHAINING
# =============================================================================

PROMPT_CHAINING = """
================================================================================
SECTION 1: PROMPT CHAINING
================================================================================

WHAT IS IT?
━━━━━━━━━━━
Sequential steps where output of one → input of next.
Break complex tasks into simpler, focused steps.

PATTERN:
  Input → Step1 → Output1 → Step2 → Output2 → Step3 → Final

BENEFITS:
1. Each step has a focused task
2. Easier to debug (inspect intermediate outputs)
3. Can use different models per step
4. More reliable than one giant prompt

EXAMPLE USE CASES:
- Research: Search → Extract → Summarize → Format
- Writing: Outline → Draft → Edit → Proofread
- Analysis: Parse → Analyze → Conclude → Report
"""
print(PROMPT_CHAINING)

print(">>> Prompt Chaining Example")
print("-" * 40)


@dataclass
class ChainResult:
    """Result from a chain step."""
    step_name: str
    output: str
    metadata: Dict[str, Any]


class PromptChain:
    """Sequential prompt chain executor."""
    
    def __init__(self):
        self.steps: List[tuple] = []  # (name, prompt_template, processor)
        self.results: List[ChainResult] = []
    
    def add_step(self, name: str, prompt_template: str, 
                 processor: Optional[Callable] = None):
        """Add a step to the chain."""
        self.steps.append((name, prompt_template, processor))
        return self
    
    def _call_llm(self, prompt: str) -> str:
        """Mock LLM call."""
        # In production: return client.chat.completions.create(...)
        return f"[LLM Response to: {prompt[:50]}...]"
    
    def run(self, initial_input: str) -> str:
        """Execute the chain."""
        current_output = initial_input
        self.results = []
        
        for name, template, processor in self.steps:
            print(f"  Step: {name}")
            
            # Format prompt with current output
            prompt = template.format(input=current_output)
            
            # Call LLM
            response = self._call_llm(prompt)
            
            # Post-process if needed
            if processor:
                response = processor(response)
            
            # Store result
            self.results.append(ChainResult(
                step_name=name,
                output=response,
                metadata={"prompt_length": len(prompt)}
            ))
            
            current_output = response
        
        return current_output


# Document analysis chain
chain = PromptChain()
chain.add_step(
    "extract",
    "Extract key facts from this document:\n{input}",
    lambda x: x.strip()
)
chain.add_step(
    "analyze", 
    "Analyze these facts and identify patterns:\n{input}"
)
chain.add_step(
    "summarize",
    "Summarize the analysis in 3 bullet points:\n{input}"
)

result = chain.run("Sample document about AI trends...")
print(f"Final result: {result}")


# =============================================================================
# SECTION 2: ROUTERS
# =============================================================================

ROUTERS = """
================================================================================
SECTION 2: ROUTERS (Conditional Branching)
================================================================================

WHAT IS IT?
━━━━━━━━━━━
Route input to different processing paths based on classification.
"Classifier → Route to different chains"

PATTERN:
  Input → Classifier → Route1 (if category A)
                     → Route2 (if category B)
                     → Route3 (if category C)

USE CASES:
- Customer support: Route to billing/technical/sales
- Document processing: Route by document type
- Query handling: Simple vs complex vs out-of-scope
"""
print(ROUTERS)

print(">>> Router Example")
print("-" * 40)


class QueryType(Enum):
    SIMPLE = "simple"
    COMPLEX = "complex"
    CODE = "code"
    OUT_OF_SCOPE = "out_of_scope"


class Router:
    """Route queries to appropriate handlers."""
    
    def __init__(self):
        self.routes: Dict[QueryType, Callable] = {}
    
    def register(self, query_type: QueryType, handler: Callable):
        """Register a handler for a query type."""
        self.routes[query_type] = handler
        return self
    
    def classify(self, query: str) -> QueryType:
        """Classify query (mock classification)."""
        # In production: Use LLM or ML classifier
        query_lower = query.lower()
        
        if any(kw in query_lower for kw in ["code", "python", "function"]):
            return QueryType.CODE
        elif any(kw in query_lower for kw in ["explain", "step by step"]):
            return QueryType.COMPLEX
        elif len(query.split()) < 10:
            return QueryType.SIMPLE
        else:
            return QueryType.COMPLEX
    
    def route(self, query: str) -> str:
        """Route query to appropriate handler."""
        query_type = self.classify(query)
        print(f"  Classified as: {query_type.value}")
        
        if query_type in self.routes:
            return self.routes[query_type](query)
        else:
            return f"No handler for {query_type}"


# Define handlers
def handle_simple(query: str) -> str:
    return f"[Quick answer]: {query}"

def handle_complex(query: str) -> str:
    return f"[Detailed explanation with steps]: {query}"

def handle_code(query: str) -> str:
    return f"[Code example]: ```python\n# Code for: {query}\n```"

# Setup router
router = Router()
router.register(QueryType.SIMPLE, handle_simple)
router.register(QueryType.COMPLEX, handle_complex)
router.register(QueryType.CODE, handle_code)

# Test routing
queries = [
    "What is Python?",
    "Write a function to sort a list",
    "Explain step by step how transformers work"
]

for q in queries:
    print(f"\nQuery: {q}")
    result = router.route(q)
    print(f"Result: {result[:60]}...")


# =============================================================================
# SECTION 3: PARALLELIZATION
# =============================================================================

PARALLELIZATION = """
================================================================================
SECTION 3: PARALLELIZATION
================================================================================

WHAT IS IT?
━━━━━━━━━━━
Run multiple independent tasks simultaneously.
Combine results when all complete.

PATTERN (Fan-out / Fan-in):
                    ┌→ Task1 ─┐
  Input → Splitter ─┼→ Task2 ─┼→ Combiner → Output
                    └→ Task3 ─┘

BENEFITS:
- Latency optimization (parallel vs sequential)
- Resource efficiency
- Deterministic pipelines

USE CASES:
- Multiple document analysis
- Parallel search across sources
- Multi-perspective analysis
"""
print(PARALLELIZATION)

print(">>> Parallelization Example")
print("-" * 40)


async def analyze_perspective(text: str, perspective: str) -> Dict:
    """Analyze text from a specific perspective."""
    # Simulate LLM call delay
    await asyncio.sleep(0.1)
    return {
        "perspective": perspective,
        "analysis": f"[{perspective} analysis of: {text[:30]}...]"
    }


async def parallel_analysis(text: str, perspectives: List[str]) -> List[Dict]:
    """Run multiple analyses in parallel."""
    tasks = [
        analyze_perspective(text, p) 
        for p in perspectives
    ]
    results = await asyncio.gather(*tasks)
    return results


def combine_analyses(results: List[Dict]) -> str:
    """Combine multiple analyses into final report."""
    report = "COMBINED ANALYSIS:\n"
    for r in results:
        report += f"- {r['perspective']}: {r['analysis']}\n"
    return report


# Demo
async def demo_parallel():
    text = "The company reported Q3 earnings above expectations..."
    perspectives = ["financial", "sentiment", "risk", "opportunity"]
    
    print(f"Analyzing from {len(perspectives)} perspectives in parallel...")
    start = time.time()
    
    results = await parallel_analysis(text, perspectives)
    combined = combine_analyses(results)
    
    elapsed = time.time() - start
    print(f"Completed in {elapsed:.2f}s (parallel)")
    print(combined)

# Run demo
asyncio.run(demo_parallel())


# =============================================================================
# SECTION 4: ORCHESTRATOR-WORKER PATTERN
# =============================================================================

ORCHESTRATOR = """
================================================================================
SECTION 4: ORCHESTRATOR-WORKER PATTERN
================================================================================

From Phase 5: Orchestrators - "Now we go multi-agent"

WHAT IS IT?
━━━━━━━━━━━
Central orchestrator decomposes tasks and delegates to specialized workers.

PATTERN:
  User Request
       ↓
  [Orchestrator] ──→ Decompose into subtasks
       │
       ├──→ [Worker 1: Research]
       ├──→ [Worker 2: Writing]
       └──→ [Worker 3: Review]
       │
  [Orchestrator] ←── Collect & combine results
       ↓
  Final Response

COMPONENTS:
1. Planner - Breaks down task
2. Workers - Execute subtasks
3. Coordinator - Manages flow & combines results
"""
print(ORCHESTRATOR)

print(">>> Orchestrator-Worker Example")
print("-" * 40)


@dataclass
class Task:
    """A subtask for workers."""
    id: str
    type: str
    content: str
    status: str = "pending"
    result: Optional[str] = None


class Worker:
    """Specialized worker agent."""
    
    def __init__(self, name: str, skills: List[str]):
        self.name = name
        self.skills = skills
    
    def can_handle(self, task_type: str) -> bool:
        return task_type in self.skills
    
    def execute(self, task: Task) -> str:
        """Execute a task."""
        print(f"    [{self.name}] Executing: {task.content[:40]}...")
        # In production: Call LLM with specialized prompt
        return f"[{self.name} result for {task.type}]"


class Orchestrator:
    """Coordinates workers to complete complex tasks."""
    
    def __init__(self):
        self.workers: List[Worker] = []
        self.tasks: List[Task] = []
    
    def add_worker(self, worker: Worker):
        self.workers.append(worker)
    
    def decompose(self, request: str) -> List[Task]:
        """Break request into subtasks."""
        # In production: Use LLM to decompose
        # Mock decomposition for demo
        return [
            Task("1", "research", f"Research: {request}"),
            Task("2", "writing", f"Write draft about: {request}"),
            Task("3", "review", f"Review and polish content")
        ]
    
    def assign_worker(self, task: Task) -> Optional[Worker]:
        """Find worker who can handle task."""
        for worker in self.workers:
            if worker.can_handle(task.type):
                return worker
        return None
    
    def run(self, request: str) -> str:
        """Execute the full workflow."""
        print(f"\n[Orchestrator] Received: {request}")
        
        # Step 1: Decompose
        print("[Orchestrator] Decomposing into subtasks...")
        self.tasks = self.decompose(request)
        print(f"[Orchestrator] Created {len(self.tasks)} tasks")
        
        # Step 2: Execute tasks
        results = []
        for task in self.tasks:
            worker = self.assign_worker(task)
            if worker:
                task.result = worker.execute(task)
                task.status = "completed"
                results.append(task.result)
            else:
                print(f"    No worker for task type: {task.type}")
        
        # Step 3: Combine results
        print("[Orchestrator] Combining results...")
        final = "\n".join(results)
        
        return final


# Setup orchestrator with workers
orchestrator = Orchestrator()
orchestrator.add_worker(Worker("Researcher", ["research", "search"]))
orchestrator.add_worker(Worker("Writer", ["writing", "drafting"]))
orchestrator.add_worker(Worker("Editor", ["review", "polish"]))

# Run
result = orchestrator.run("Write a blog post about RAG systems")
print(f"\nFinal output:\n{result}")


# =============================================================================
# SECTION 5: MULTI-AGENT COORDINATION
# =============================================================================

MULTI_AGENT = """
================================================================================
SECTION 5: MULTI-AGENT COORDINATION
================================================================================

PATTERNS:
━━━━━━━━━
1. SEQUENTIAL: Agent1 → Agent2 → Agent3
2. HIERARCHICAL: Supervisor → Workers
3. PEER-TO-PEER: Agents communicate directly
4. DEBATE: Agents argue, synthesize best answer

BLOG GENERATOR EXAMPLE (from roadmap):
- Planner: Creates outline
- Writer: Writes sections
- Editor: Reviews and improves
"""
print(MULTI_AGENT)

print(">>> Multi-Agent Blog Generator")
print("-" * 40)


class BlogAgent:
    """Base class for blog agents."""
    
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
    
    def process(self, input_data: Dict) -> Dict:
        raise NotImplementedError


class PlannerAgent(BlogAgent):
    def __init__(self):
        super().__init__("Planner", "Create outline")
    
    def process(self, input_data: Dict) -> Dict:
        topic = input_data.get("topic", "")
        print(f"  [{self.name}] Creating outline for: {topic}")
        return {
            "outline": [
                "1. Introduction",
                "2. Key Concepts",
                "3. Implementation",
                "4. Conclusion"
            ],
            "topic": topic
        }


class WriterAgent(BlogAgent):
    def __init__(self):
        super().__init__("Writer", "Write sections")
    
    def process(self, input_data: Dict) -> Dict:
        outline = input_data.get("outline", [])
        print(f"  [{self.name}] Writing {len(outline)} sections...")
        sections = {
            section: f"[Content for {section}]"
            for section in outline
        }
        return {"sections": sections}


class EditorAgent(BlogAgent):
    def __init__(self):
        super().__init__("Editor", "Review and improve")
    
    def process(self, input_data: Dict) -> Dict:
        sections = input_data.get("sections", {})
        print(f"  [{self.name}] Editing {len(sections)} sections...")
        edited = {
            k: f"[EDITED] {v}"
            for k, v in sections.items()
        }
        return {"final_content": edited}


class BlogPipeline:
    """Multi-agent blog generation pipeline."""
    
    def __init__(self):
        self.agents = [
            PlannerAgent(),
            WriterAgent(),
            EditorAgent()
        ]
    
    def generate(self, topic: str) -> str:
        """Run the full pipeline."""
        print(f"\n[Pipeline] Generating blog about: {topic}\n")
        
        data = {"topic": topic}
        
        for agent in self.agents:
            data.update(agent.process(data))
        
        # Format final output
        final = data.get("final_content", {})
        blog = f"# {topic}\n\n"
        for section, content in final.items():
            blog += f"## {section}\n{content}\n\n"
        
        return blog


# Generate blog
pipeline = BlogPipeline()
blog = pipeline.generate("Understanding RAG Systems")
print(f"\nGenerated Blog:\n{blog[:300]}...")


# =============================================================================
# INTERVIEW QUESTIONS
# =============================================================================

INTERVIEW_QA = """
================================================================================
WORKFLOWS & ORCHESTRATION INTERVIEW QUESTIONS
================================================================================

Q1: What is prompt chaining?
A: Sequential processing where output of one prompt becomes input to the next.
   Benefits: Focused steps, easier debugging, different models per step.

Q2: When should you use prompt chaining vs single prompt?
A: Chaining: Complex multi-step tasks, need intermediate validation.
   Single: Simple tasks, latency-critical, when context matters.

Q3: What is the router pattern?
A: Classify input and route to different processing paths.
   Example: Customer query → classify → route to billing/tech/sales handler.

Q4: Explain fan-out/fan-in pattern.
A: Split work into parallel tasks (fan-out), run concurrently,
   combine results (fan-in). Reduces latency for independent tasks.

Q5: What is the orchestrator-worker pattern?
A: Central orchestrator decomposes tasks, delegates to specialized workers,
   combines results. Used for complex multi-step workflows.

Q6: How do you handle failures in workflows?
A: 1. Retry with backoff
   2. Checkpoint state for resume
   3. Fallback paths
   4. Graceful degradation

Q7: When should you NOT use multi-agent systems?
A: - Simple tasks (over-engineering)
   - Latency-critical applications
   - Cost-sensitive scenarios (more LLM calls)
   - When single agent can handle it

Q8: How do agents communicate in multi-agent systems?
A: - Shared state (LangGraph state)
   - Message passing
   - Tool calls between agents
   - Orchestrator coordination

Q9: What is the debate pattern in multi-agent?
A: Multiple agents argue different perspectives, then synthesize.
   Improves reasoning by considering multiple viewpoints.

Q10: How do you optimize latency in workflows?
A: 1. Parallelize independent steps
   2. Cache intermediate results
   3. Use smaller models for classification
   4. Stream responses where possible
"""
print(INTERVIEW_QA)


# =============================================================================
# SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("✅ WORKFLOWS & ORCHESTRATION COMPLETE!")
print("=" * 70)
print("""
COVERED FROM ROADMAP:
✓ Phase 4 - Workflows
  ✓ Prompt Chaining
  ✓ Routers (Conditional Branching)
  ✓ Parallelization (Fan-out/Fan-in)
  
✓ Phase 5 - Orchestrators
  ✓ Orchestrator-Worker Pattern
  ✓ Multi-Agent Coordination
  ✓ Blog Generator (Planner + Writer + Editor)
""")
