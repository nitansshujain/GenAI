"""
🟣 PHASE 3: LangGraph Fundamentals
===================================

Building stateful AI agents with graphs
"""

from typing import Dict, List, Any, TypedDict, Annotated
from dataclasses import dataclass
from enum import Enum
import json

print("=" * 60)
print("🔷 LANGGRAPH FUNDAMENTALS")
print("=" * 60)

# =============================================================================
# 1. WHAT IS LANGGRAPH?
# =============================================================================

EXPLANATION = """
================================================================================
LANGGRAPH - State Machines for AI Agents
================================================================================

What is LangGraph?
- Framework for building STATEFUL AI agents
- Uses GRAPH structure (nodes + edges)
- Enables complex workflows with cycles
- Built on LangChain but more powerful

Key Concepts:
1. STATE: Shared data that flows through the graph
2. NODES: Functions that process/modify state
3. EDGES: Connections between nodes (can be conditional)
4. GRAPH: The overall workflow

Why use LangGraph?
- Complex multi-step reasoning
- Tool usage with loops
- Human-in-the-loop
- Conditional branching
- State persistence
"""
print(EXPLANATION)

# =============================================================================
# 2. STATE DEFINITION
# =============================================================================

print("\n" + "=" * 60)
print("1. STATE DEFINITION")
print("=" * 60)

# Using TypedDict for state schema
class AgentState(TypedDict):
    """State that flows through the graph."""
    messages: List[Dict[str, str]]
    current_step: str
    tool_results: List[Dict[str, Any]]
    final_answer: str
    iteration: int

# Initial state
initial_state: AgentState = {
    "messages": [],
    "current_step": "start",
    "tool_results": [],
    "final_answer": "",
    "iteration": 0
}

print("State schema:")
print(f"  messages: List of chat messages")
print(f"  current_step: Current node in graph")
print(f"  tool_results: Results from tool calls")
print(f"  final_answer: Final response to user")
print(f"  iteration: Loop counter")

# =============================================================================
# 3. NODES - Processing Functions
# =============================================================================

print("\n" + "=" * 60)
print("2. NODES - Processing Functions")
print("=" * 60)

def agent_node(state: AgentState) -> AgentState:
    """
    Agent node - decides what to do next.
    Returns updated state.
    """
    print(f"  [Agent] Processing, iteration {state['iteration']}")
    
    # Simulate LLM decision
    messages = state["messages"]
    last_message = messages[-1]["content"] if messages else ""
    
    # Update state
    new_state = state.copy()
    new_state["current_step"] = "agent"
    new_state["iteration"] = state["iteration"] + 1
    
    return new_state

def tool_node(state: AgentState) -> AgentState:
    """
    Tool node - executes tools.
    """
    print(f"  [Tool] Executing tool...")
    
    new_state = state.copy()
    new_state["tool_results"].append({
        "tool": "search",
        "result": "Tool execution result"
    })
    new_state["current_step"] = "tool"
    
    return new_state

def response_node(state: AgentState) -> AgentState:
    """
    Response node - generates final answer.
    """
    print(f"  [Response] Generating answer...")
    
    new_state = state.copy()
    new_state["final_answer"] = "Here is the final answer."
    new_state["current_step"] = "end"
    
    return new_state

# =============================================================================
# 4. EDGES - Routing Logic
# =============================================================================

print("\n" + "=" * 60)
print("3. EDGES - Routing Logic")
print("=" * 60)

def should_use_tool(state: AgentState) -> str:
    """
    Conditional edge - decides next node.
    Returns name of next node.
    """
    # In reality, this checks LLM output for tool calls
    if state["iteration"] < 2:
        return "tool"  # Use tool
    else:
        return "response"  # Generate response

def should_continue(state: AgentState) -> str:
    """
    Check if agent should continue.
    """
    if state["iteration"] >= 3:
        return "end"
    return "continue"

print("Edge types:")
print("  - Direct: A -> B (always go to B)")
print("  - Conditional: A -> [B or C] (based on function)")

# =============================================================================
# 5. SIMPLE GRAPH IMPLEMENTATION
# =============================================================================

print("\n" + "=" * 60)
print("4. SIMPLE GRAPH IMPLEMENTATION")
print("=" * 60)

class SimpleGraph:
    """Simple graph implementation (mimics LangGraph concepts)."""
    
    def __init__(self):
        self.nodes: Dict[str, callable] = {}
        self.edges: Dict[str, str] = {}
        self.conditional_edges: Dict[str, callable] = {}
        self.entry_point: str = None
        self.end_points: List[str] = []
    
    def add_node(self, name: str, func: callable) -> "SimpleGraph":
        """Add a node to the graph."""
        self.nodes[name] = func
        return self
    
    def add_edge(self, from_node: str, to_node: str) -> "SimpleGraph":
        """Add a direct edge."""
        self.edges[from_node] = to_node
        return self
    
    def add_conditional_edge(
        self,
        from_node: str,
        condition: callable,
        edge_map: Dict[str, str]
    ) -> "SimpleGraph":
        """Add a conditional edge."""
        self.conditional_edges[from_node] = (condition, edge_map)
        return self
    
    def set_entry(self, node: str) -> "SimpleGraph":
        """Set entry point."""
        self.entry_point = node
        return self
    
    def set_end(self, node: str) -> "SimpleGraph":
        """Set end point."""
        self.end_points.append(node)
        return self
    
    def run(self, initial_state: Dict, max_iterations: int = 10) -> Dict:
        """Execute the graph."""
        state = initial_state.copy()
        current_node = self.entry_point
        iterations = 0
        
        print(f"\nExecuting graph:")
        
        while current_node and iterations < max_iterations:
            print(f"\n  Step {iterations + 1}: Node '{current_node}'")
            
            # Execute node
            if current_node in self.nodes:
                state = self.nodes[current_node](state)
            
            # Check if end
            if current_node in self.end_points:
                print(f"  Reached end node: {current_node}")
                break
            
            # Get next node
            if current_node in self.conditional_edges:
                condition, edge_map = self.conditional_edges[current_node]
                result = condition(state)
                current_node = edge_map.get(result)
                print(f"  Conditional: {result} -> {current_node}")
            elif current_node in self.edges:
                current_node = self.edges[current_node]
            else:
                current_node = None
            
            iterations += 1
        
        return state

# Build the graph
graph = SimpleGraph()

# Add nodes
graph.add_node("agent", agent_node)
graph.add_node("tool", tool_node)
graph.add_node("response", response_node)

# Add edges
graph.set_entry("agent")
graph.add_conditional_edge(
    "agent",
    should_use_tool,
    {"tool": "tool", "response": "response"}
)
graph.add_edge("tool", "agent")  # Loop back
graph.set_end("response")

# Run the graph
initial_state = {
    "messages": [{"role": "user", "content": "Search for AI news"}],
    "current_step": "start",
    "tool_results": [],
    "final_answer": "",
    "iteration": 0
}

final_state = graph.run(initial_state)
print(f"\nFinal state:")
print(f"  Iterations: {final_state['iteration']}")
print(f"  Tool results: {len(final_state['tool_results'])}")
print(f"  Answer: {final_state['final_answer']}")

# =============================================================================
# 6. REAL LANGGRAPH CODE
# =============================================================================

print("\n" + "=" * 60)
print("5. REAL LANGGRAPH CODE")
print("=" * 60)

LANGGRAPH_CODE = '''
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from typing import TypedDict, Annotated
from operator import add

class AgentState(TypedDict):
    messages: Annotated[list, add]  # append messages
    
# Create graph
workflow = StateGraph(AgentState)

# Define nodes
def agent(state):
    messages = state["messages"]
    response = llm.invoke(messages)
    return {"messages": [response]}

def should_continue(state):
    last_message = state["messages"][-1]
    if last_message.tool_calls:
        return "tools"
    return "end"

# Add nodes
workflow.add_node("agent", agent)
workflow.add_node("tools", ToolNode(tools))

# Add edges
workflow.set_entry_point("agent")
workflow.add_conditional_edges(
    "agent",
    should_continue,
    {"tools": "tools", "end": END}
)
workflow.add_edge("tools", "agent")

# Compile
app = workflow.compile()

# Run
result = app.invoke({"messages": [HumanMessage(content="Hello")]})
'''
print(LANGGRAPH_CODE)

# =============================================================================
# 7. REACT AGENT PATTERN
# =============================================================================

print("\n" + "=" * 60)
print("6. REACT AGENT PATTERN")
print("=" * 60)

REACT = """
ReAct = Reasoning + Acting
===========================

Pattern:
1. REASON: Think about what to do
2. ACT: Call a tool
3. OBSERVE: See the result
4. Repeat until done

In LangGraph:

    ┌──────────┐
    │  Start   │
    └────┬─────┘
         │
    ┌────▼─────┐
    │  Agent   │◄────────┐
    │ (reason) │         │
    └────┬─────┘         │
         │               │
    ┌────▼─────┐         │
    │ Decision │         │
    └────┬─────┘         │
         │               │
    ┌────┴─────┐         │
    ▼          ▼         │
  Tools      END         │
    │                    │
    └────────────────────┘
"""
print(REACT)

print("\n" + "=" * 60)
print("✅ LangGraph Fundamentals Complete!")
print("=" * 60)
