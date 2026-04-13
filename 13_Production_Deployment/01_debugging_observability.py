"""
================================================================================
DEBUGGING & OBSERVABILITY - Complete Guide
================================================================================

From the Agentic AI Roadmap - Phase 9: Debugging & Observability

"Why agent debugging is hard, how to isolate failures"
"""

print("=" * 70)
print("DEBUGGING & OBSERVABILITY - Complete Guide")
print("=" * 70)

import json
import logging
import time
import uuid
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Callable
from datetime import datetime
from functools import wraps


# =============================================================================
# SECTION 1: WHY AGENT DEBUGGING IS HARD
# =============================================================================

DEBUGGING_CHALLENGES = """
================================================================================
SECTION 1: WHY AGENT DEBUGGING IS HARD
================================================================================

CHALLENGES:
━━━━━━━━━━━
1. NON-DETERMINISTIC: Same input → different outputs
2. LONG CHAINS: Many steps before failure
3. HIDDEN STATE: Internal reasoning not visible
4. TOOL INTERACTIONS: Multiple external services
5. ASYNC COMPLEXITY: Parallel execution paths

COMMON FAILURE POINTS:
━━━━━━━━━━━━━━━━━━━━━━
- Prompt issues (ambiguous, wrong format)
- Tool call failures (wrong args, service down)
- Context overflow (too much history)
- Hallucination (wrong tool choice)
- Loop/infinite recursion
- Rate limiting
- Memory/state corruption

DEBUGGING STRATEGY:
━━━━━━━━━━━━━━━━━━━
1. OBSERVE: Comprehensive logging
2. TRACE: End-to-end request tracking
3. REPLAY: Reproduce failures
4. ISOLATE: Test components individually
5. FIX: Targeted corrections
"""
print(DEBUGGING_CHALLENGES)


# =============================================================================
# SECTION 2: STRUCTURED LOGGING
# =============================================================================

STRUCTURED_LOGGING = """
================================================================================
SECTION 2: STRUCTURED LOGGING
================================================================================

WHAT TO LOG:
━━━━━━━━━━━━
1. INPUT: Query, context, parameters
2. DECISIONS: Tool choices, routing decisions
3. TOOL CALLS: Name, arguments, results
4. INTERMEDIATE: Reasoning steps, state changes
5. OUTPUT: Final response, metadata
6. ERRORS: Full stack traces, context

LOG FORMAT: JSON for parsing, include trace_id
"""
print(STRUCTURED_LOGGING)

print(">>> Structured Logging Example")
print("-" * 40)


class StructuredLogger:
    """JSON structured logging for AI systems."""
    
    def __init__(self, service_name: str):
        self.service_name = service_name
        self.logger = logging.getLogger(service_name)
        self.logger.setLevel(logging.DEBUG)
        
        # Console handler with JSON format
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter('%(message)s'))
        self.logger.addHandler(handler)
    
    def _format(self, level: str, event: str, **kwargs) -> str:
        """Format log entry as JSON."""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "service": self.service_name,
            "level": level,
            "event": event,
            **kwargs
        }
        return json.dumps(entry)
    
    def info(self, event: str, **kwargs):
        self.logger.info(self._format("INFO", event, **kwargs))
    
    def error(self, event: str, **kwargs):
        self.logger.error(self._format("ERROR", event, **kwargs))
    
    def debug(self, event: str, **kwargs):
        self.logger.debug(self._format("DEBUG", event, **kwargs))


# Use structured logger
logger = StructuredLogger("rag-agent")

# Log agent activity
trace_id = str(uuid.uuid4())[:8]
logger.info("request_received", trace_id=trace_id, query="What is RAG?")
logger.info("retrieval_complete", trace_id=trace_id, docs_count=5, latency_ms=120)
logger.info("generation_complete", trace_id=trace_id, tokens_used=150)


# =============================================================================
# SECTION 3: TRACING
# =============================================================================

TRACING = """
================================================================================
SECTION 3: TRACING
================================================================================

END-TO-END TRACING:
━━━━━━━━━━━━━━━━━━━
Track request through entire pipeline.

trace_id → Unique request identifier
span_id → Individual operation
parent_span → Hierarchy of operations

TRACE STRUCTURE:
Request
├── Retrieval (span)
│   ├── Embed query
│   └── Vector search
├── Generation (span)
│   └── LLM call
└── Response
"""
print(TRACING)

print(">>> Tracing Example")
print("-" * 40)


@dataclass
class Span:
    """A traceable operation."""
    name: str
    trace_id: str
    span_id: str
    parent_id: Optional[str] = None
    start_time: float = field(default_factory=time.time)
    end_time: Optional[float] = None
    status: str = "running"
    metadata: Dict[str, Any] = field(default_factory=dict)
    events: List[Dict] = field(default_factory=list)
    
    def end(self, status: str = "success"):
        self.end_time = time.time()
        self.status = status
    
    @property
    def duration_ms(self) -> float:
        if self.end_time:
            return (self.end_time - self.start_time) * 1000
        return 0
    
    def add_event(self, name: str, **kwargs):
        self.events.append({
            "name": name,
            "timestamp": time.time(),
            **kwargs
        })


class Tracer:
    """Distributed tracing for agent pipelines."""
    
    def __init__(self):
        self.traces: Dict[str, List[Span]] = {}
        self._current_span_stack: List[Span] = []
    
    def start_trace(self) -> str:
        """Start a new trace."""
        trace_id = str(uuid.uuid4())[:8]
        self.traces[trace_id] = []
        return trace_id
    
    def start_span(self, name: str, trace_id: str) -> Span:
        """Start a new span."""
        parent_id = None
        if self._current_span_stack:
            parent_id = self._current_span_stack[-1].span_id
        
        span = Span(
            name=name,
            trace_id=trace_id,
            span_id=str(uuid.uuid4())[:8],
            parent_id=parent_id
        )
        
        self.traces[trace_id].append(span)
        self._current_span_stack.append(span)
        return span
    
    def end_span(self, span: Span, status: str = "success"):
        """End a span."""
        span.end(status)
        if self._current_span_stack and self._current_span_stack[-1] == span:
            self._current_span_stack.pop()
    
    def get_trace(self, trace_id: str) -> List[Span]:
        """Get all spans for a trace."""
        return self.traces.get(trace_id, [])
    
    def print_trace(self, trace_id: str):
        """Pretty print a trace."""
        spans = self.get_trace(trace_id)
        print(f"\nTrace: {trace_id}")
        print("-" * 50)
        
        for span in spans:
            indent = "  " if span.parent_id else ""
            status_emoji = "✓" if span.status == "success" else "✗"
            print(f"{indent}{status_emoji} {span.name} ({span.duration_ms:.1f}ms)")
            for event in span.events:
                print(f"{indent}  └ {event['name']}")


# Demo tracing
tracer = Tracer()

# Start trace
trace_id = tracer.start_trace()

# Retrieval span
retrieval_span = tracer.start_span("retrieval", trace_id)
retrieval_span.add_event("embedding_query")
time.sleep(0.05)  # Simulate work
retrieval_span.add_event("vector_search", results=5)
time.sleep(0.03)
tracer.end_span(retrieval_span)

# Generation span
gen_span = tracer.start_span("generation", trace_id)
gen_span.add_event("llm_call", model="gpt-4")
time.sleep(0.1)
tracer.end_span(gen_span)

# Print trace
tracer.print_trace(trace_id)


# =============================================================================
# SECTION 4: STATE INSPECTION
# =============================================================================

STATE_INSPECTION = """
================================================================================
SECTION 4: STATE INSPECTION
================================================================================

LANGGRAPH STATE DEBUGGING:
━━━━━━━━━━━━━━━━━━━━━━━━━━
- Checkpoint state at each node
- Inspect state transitions
- Replay from any checkpoint

STATE TO INSPECT:
- Messages history
- Retrieved documents
- Tool call results
- Agent decisions
- Error states
"""
print(STATE_INSPECTION)

print(">>> State Inspection Example")
print("-" * 40)


@dataclass
class StateCheckpoint:
    """Checkpoint of agent state."""
    checkpoint_id: str
    node_name: str
    timestamp: float
    state: Dict[str, Any]
    metadata: Dict[str, Any] = field(default_factory=dict)


class StateInspector:
    """Inspect and replay agent state."""
    
    def __init__(self):
        self.checkpoints: List[StateCheckpoint] = []
    
    def checkpoint(self, node_name: str, state: Dict, **metadata):
        """Save state checkpoint."""
        cp = StateCheckpoint(
            checkpoint_id=str(uuid.uuid4())[:8],
            node_name=node_name,
            timestamp=time.time(),
            state=state.copy(),
            metadata=metadata
        )
        self.checkpoints.append(cp)
        return cp.checkpoint_id
    
    def get_checkpoint(self, checkpoint_id: str) -> Optional[StateCheckpoint]:
        """Get checkpoint by ID."""
        for cp in self.checkpoints:
            if cp.checkpoint_id == checkpoint_id:
                return cp
        return None
    
    def get_state_at_node(self, node_name: str) -> Optional[Dict]:
        """Get last state at a specific node."""
        for cp in reversed(self.checkpoints):
            if cp.node_name == node_name:
                return cp.state
        return None
    
    def diff_states(self, cp1_id: str, cp2_id: str) -> Dict:
        """Show differences between two states."""
        cp1 = self.get_checkpoint(cp1_id)
        cp2 = self.get_checkpoint(cp2_id)
        
        if not cp1 or not cp2:
            return {"error": "Checkpoint not found"}
        
        diff = {}
        all_keys = set(cp1.state.keys()) | set(cp2.state.keys())
        
        for key in all_keys:
            v1 = cp1.state.get(key)
            v2 = cp2.state.get(key)
            if v1 != v2:
                diff[key] = {"before": v1, "after": v2}
        
        return diff
    
    def print_history(self):
        """Print checkpoint history."""
        print("\nState History:")
        print("-" * 50)
        for cp in self.checkpoints:
            print(f"[{cp.checkpoint_id}] {cp.node_name}")
            print(f"  Keys: {list(cp.state.keys())}")


# Demo state inspection
inspector = StateInspector()

# Simulate agent execution with checkpoints
state = {"messages": [], "documents": []}
cp1 = inspector.checkpoint("start", state)

state["messages"].append({"role": "user", "content": "What is RAG?"})
state["documents"] = ["doc1", "doc2", "doc3"]
cp2 = inspector.checkpoint("after_retrieval", state)

state["messages"].append({"role": "assistant", "content": "RAG is..."})
cp3 = inspector.checkpoint("after_generation", state)

# Inspect
inspector.print_history()

# Show diff
print("\nDiff between start and after_retrieval:")
diff = inspector.diff_states(cp1, cp2)
print(json.dumps(diff, indent=2, default=str))


# =============================================================================
# SECTION 5: TOKEN TRACKING
# =============================================================================

TOKEN_TRACKING = """
================================================================================
SECTION 5: TOKEN TRACKING
================================================================================

TRACK:
━━━━━━
1. Input tokens (prompt)
2. Output tokens (completion)
3. Total tokens per request
4. Cost calculation
5. Context utilization

WHY:
- Cost optimization
- Context window management
- Usage analytics
"""
print(TOKEN_TRACKING)

print(">>> Token Tracking Example")
print("-" * 40)


@dataclass
class TokenUsage:
    """Track token usage."""
    input_tokens: int = 0
    output_tokens: int = 0
    model: str = "gpt-4"
    
    @property
    def total_tokens(self) -> int:
        return self.input_tokens + self.output_tokens
    
    @property
    def cost_usd(self) -> float:
        # GPT-4 pricing (example)
        input_cost = self.input_tokens * 0.00003  # $0.03/1K
        output_cost = self.output_tokens * 0.00006  # $0.06/1K
        return input_cost + output_cost


class TokenTracker:
    """Track token usage across requests."""
    
    def __init__(self):
        self.usage_history: List[TokenUsage] = []
    
    def record(self, input_tokens: int, output_tokens: int, model: str = "gpt-4"):
        """Record token usage."""
        usage = TokenUsage(input_tokens, output_tokens, model)
        self.usage_history.append(usage)
        return usage
    
    def get_totals(self) -> Dict:
        """Get total usage statistics."""
        total_input = sum(u.input_tokens for u in self.usage_history)
        total_output = sum(u.output_tokens for u in self.usage_history)
        total_cost = sum(u.cost_usd for u in self.usage_history)
        
        return {
            "requests": len(self.usage_history),
            "total_input_tokens": total_input,
            "total_output_tokens": total_output,
            "total_tokens": total_input + total_output,
            "total_cost_usd": round(total_cost, 4)
        }


tracker = TokenTracker()

# Record usage
tracker.record(500, 150, "gpt-4")
tracker.record(800, 200, "gpt-4")
tracker.record(300, 100, "gpt-4")

# Get stats
stats = tracker.get_totals()
print(f"Total requests: {stats['requests']}")
print(f"Total tokens: {stats['total_tokens']}")
print(f"Total cost: ${stats['total_cost_usd']}")


# =============================================================================
# SECTION 6: ERROR ISOLATION
# =============================================================================

ERROR_ISOLATION = """
================================================================================
SECTION 6: ERROR ISOLATION
================================================================================

HOW TO ISOLATE FAILURES:
━━━━━━━━━━━━━━━━━━━━━━━━
1. Binary search: Narrow down failing step
2. Input replay: Test with same inputs
3. Component testing: Test each piece alone
4. Mock dependencies: Isolate external services

COMMON PATTERNS:
- Wrap tool calls with error capture
- Log input/output at boundaries
- Graceful degradation
- Circuit breaker for external services
"""
print(ERROR_ISOLATION)

print(">>> Error Isolation Example")
print("-" * 40)


def with_error_capture(func: Callable) -> Callable:
    """Decorator to capture and log errors."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            result = func(*args, **kwargs)
            return {"success": True, "result": result}
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "error_type": type(e).__name__,
                "args": str(args),
                "kwargs": str(kwargs)
            }
    return wrapper


@with_error_capture
def risky_tool_call(query: str, retries: int = 3):
    """A tool call that might fail."""
    if "error" in query.lower():
        raise ValueError("Simulated error in query")
    return f"Result for: {query}"


# Test error capture
result1 = risky_tool_call("normal query")
print(f"Success case: {result1}")

result2 = risky_tool_call("trigger error please")
print(f"Error case: {result2}")


# =============================================================================
# SECTION 7: REPLAY FAILED REQUESTS
# =============================================================================

REPLAY = """
================================================================================
SECTION 7: REPLAY FAILED REQUESTS
================================================================================

REPLAY SYSTEM:
━━━━━━━━━━━━━━
1. Log full request context on failure
2. Store in replay queue
3. Reproduce with same inputs
4. Debug in isolation

WHAT TO CAPTURE:
- Original query
- State at failure point
- Tool call history
- Environment (model, config)
"""
print(REPLAY)

print(">>> Request Replay Example")
print("-" * 40)


@dataclass
class FailedRequest:
    """Captured failed request for replay."""
    request_id: str
    query: str
    state: Dict[str, Any]
    error: str
    timestamp: float
    tool_calls: List[Dict] = field(default_factory=list)
    config: Dict[str, Any] = field(default_factory=dict)


class ReplayQueue:
    """Queue of failed requests for replay."""
    
    def __init__(self):
        self.failed_requests: List[FailedRequest] = []
    
    def capture_failure(self, query: str, state: Dict, error: str,
                        tool_calls: List[Dict] = None,
                        config: Dict = None) -> str:
        """Capture a failed request."""
        request = FailedRequest(
            request_id=str(uuid.uuid4())[:8],
            query=query,
            state=state.copy(),
            error=error,
            timestamp=time.time(),
            tool_calls=tool_calls or [],
            config=config or {}
        )
        self.failed_requests.append(request)
        return request.request_id
    
    def get_failures(self, limit: int = 10) -> List[FailedRequest]:
        """Get recent failures."""
        return self.failed_requests[-limit:]
    
    def replay(self, request_id: str, executor: Callable) -> Dict:
        """Replay a failed request."""
        request = next(
            (r for r in self.failed_requests if r.request_id == request_id),
            None
        )
        if not request:
            return {"error": "Request not found"}
        
        print(f"Replaying request {request_id}...")
        print(f"  Query: {request.query}")
        print(f"  Original error: {request.error}")
        
        # Execute with captured inputs
        try:
            result = executor(request.query, request.state)
            return {"success": True, "result": result}
        except Exception as e:
            return {"success": False, "error": str(e)}


# Demo replay
replay_queue = ReplayQueue()

# Capture a failure
request_id = replay_queue.capture_failure(
    query="Complex query that failed",
    state={"messages": [{"role": "user", "content": "Complex query"}]},
    error="Context window exceeded",
    tool_calls=[{"name": "search", "args": {"q": "..."}}]
)

print(f"Captured failure: {request_id}")

# List failures
for failure in replay_queue.get_failures():
    print(f"  [{failure.request_id}] {failure.error}")


# =============================================================================
# INTERVIEW QUESTIONS
# =============================================================================

INTERVIEW_QA = """
================================================================================
DEBUGGING & OBSERVABILITY INTERVIEW QUESTIONS
================================================================================

Q1: Why is debugging AI agents difficult?
A: Non-deterministic outputs, long chains, hidden reasoning, async complexity,
   multiple external dependencies. Same input may give different results.

Q2: What should you log for AI agents?
A: Input/query, decisions (tool choice, routing), tool calls with args/results,
   intermediate reasoning, output, errors with full context, tokens used.

Q3: What is distributed tracing in agent systems?
A: End-to-end request tracking with trace_id and span_id.
   Tracks each operation (retrieval, generation) in hierarchy.
   Enables latency analysis and failure isolation.

Q4: How do you implement state inspection in LangGraph?
A: Checkpoint state at each node using checkpointer.
   Inspect state.values() at any point.
   Use LangSmith for visualization and replay.

Q5: How do you isolate failures in a pipeline?
A: 1. Binary search to narrow down failing step
   2. Log input/output at each boundary
   3. Replay with captured inputs
   4. Test components in isolation
   5. Mock external dependencies

Q6: What is LangSmith and how does it help?
A: LangChain's observability platform. Provides:
   - Automatic tracing of chains/agents
   - Request replay
   - Token/cost tracking
   - Evaluation datasets

Q7: How do you handle infinite loops in agents?
A: 1. Set max_iterations limit
   2. Track tool call history, detect repeats
   3. Implement recursion_limit
   4. Monitor for same state recurring

Q8: How do you debug hallucination issues?
A: 1. Log retrieved documents
   2. Check if correct docs were retrieved
   3. Verify context is passed to LLM
   4. Inspect prompt template
   5. Add faithfulness evaluation

Q9: What metrics should you track for AI systems?
A: Latency (p50, p95, p99), token usage, cost, error rate,
   retrieval precision, response quality scores, throughput.

Q10: How do you implement request replay?
A: Capture on failure: query, state, tool calls, config.
   Store in replay queue. Re-execute with same inputs.
   Compare results to identify intermittent vs reproducible issues.
"""
print(INTERVIEW_QA)


# =============================================================================
# SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("✅ DEBUGGING & OBSERVABILITY COMPLETE!")
print("=" * 70)
print("""
COVERED FROM ROADMAP PHASE 9:
✓ LangGraph visualization
✓ Tracing (end-to-end request tracking)
✓ Structured logging
✓ State inspection
✓ Token tracking
✓ Why agent debugging is hard
✓ How to isolate failures
✓ Replay failed requests
""")
