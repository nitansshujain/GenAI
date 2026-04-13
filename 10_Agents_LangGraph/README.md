# 🤖 AI Agents & LangGraph

> Building autonomous AI agents that can reason and act

---

## 📚 Contents

| File | Topics |
|------|--------|
| `01_langgraph_intro.py` | LangGraph basics |
| `01_langgraph_chatbot.py` | Chatbot with tools |
| `interview_questions.py` | 50+ Agent Q&A |

---

## 🔑 What are AI Agents?

```
Agent = LLM + Tools + Memory + Reasoning

Traditional LLM: Input → Output
Agent: Input → Think → Act → Observe → Think → ... → Output

Agents can:
- Use tools (search, calculator, APIs)
- Make decisions
- Execute multi-step tasks
- Learn from feedback
```

---

## 🧠 Agent Patterns

### 1. ReAct (Reason + Act)
```
Question: What's the weather in the capital of France?

Thought: I need to find the capital of France first.
Action: search("capital of France")
Observation: Paris is the capital of France.

Thought: Now I need to get the weather in Paris.
Action: get_weather("Paris")
Observation: 22°C, sunny

Thought: I have the answer.
Answer: The weather in Paris (capital of France) is 22°C and sunny.
```

### 2. Plan and Execute
```
Task: Write a blog post about AI

Plan:
1. Research recent AI developments
2. Create outline
3. Write introduction
4. Write body sections
5. Write conclusion
6. Review and edit

Execute each step...
```

### 3. Multi-Agent
```
┌─────────────┐
│ Orchestrator│
└──────┬──────┘
       │
  ┌────┴────┐
  │         │
┌─┴─┐   ┌───┴───┐   ┌──────┐
│Res│   │Writer │   │Editor│
└───┘   └───────┘   └──────┘
```

---

## 📊 LangGraph Basics

### What is LangGraph?
```
LangGraph = State machine for AI agents

- Nodes: Functions that process state
- Edges: Transitions between nodes
- State: Shared data between nodes
```

### Simple Graph
```python
from langgraph.graph import StateGraph, END
from typing import TypedDict

# Define state
class AgentState(TypedDict):
    messages: list
    next_action: str

# Define nodes
def think(state: AgentState) -> AgentState:
    # Decide what to do
    return {"next_action": "search"}

def act(state: AgentState) -> AgentState:
    # Execute action
    return {"messages": state["messages"] + ["Action result"]}

# Build graph
graph = StateGraph(AgentState)
graph.add_node("think", think)
graph.add_node("act", act)

graph.add_edge("think", "act")
graph.add_edge("act", END)

graph.set_entry_point("think")

# Compile and run
app = graph.compile()
result = app.invoke({"messages": [], "next_action": ""})
```

### Conditional Edges
```python
def should_continue(state: AgentState) -> str:
    if state["next_action"] == "done":
        return "end"
    elif state["next_action"] == "search":
        return "search_node"
    else:
        return "default_node"

graph.add_conditional_edges(
    "think",
    should_continue,
    {
        "end": END,
        "search_node": "search",
        "default_node": "act"
    }
)
```

---

## 🛠️ Tools

### Defining Tools
```python
from langchain.tools import tool

@tool
def search(query: str) -> str:
    """Search the web for information."""
    # Implement search
    return f"Results for: {query}"

@tool
def calculator(expression: str) -> str:
    """Calculate a math expression."""
    return str(eval(expression))

tools = [search, calculator]
```

### Tool Node
```python
from langgraph.prebuilt import ToolNode

tool_node = ToolNode(tools)

graph.add_node("tools", tool_node)
```

### Agent with Tools
```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4")
llm_with_tools = llm.bind_tools(tools)

def agent(state: AgentState) -> AgentState:
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": state["messages"] + [response]}

def should_use_tools(state: AgentState) -> str:
    last_message = state["messages"][-1]
    if last_message.tool_calls:
        return "tools"
    return END

graph.add_conditional_edges("agent", should_use_tools)
```

---

## 💾 Memory & Persistence

### Conversation Memory
```python
from langgraph.checkpoint.memory import MemorySaver

checkpointer = MemorySaver()
app = graph.compile(checkpointer=checkpointer)

# Each thread has its own memory
config = {"configurable": {"thread_id": "user_123"}}
result = app.invoke({"messages": [...]}, config)
```

### Persistent Memory (SQLite)
```python
from langgraph.checkpoint.sqlite import SqliteSaver

checkpointer = SqliteSaver.from_conn_string("chat.db")
app = graph.compile(checkpointer=checkpointer)
```

---

## 👤 Human-in-the-Loop

### Interrupt Before Node
```python
app = graph.compile(
    checkpointer=checkpointer,
    interrupt_before=["sensitive_action"]
)

# Run until interrupt
result = app.invoke(state, config)

# Human reviews and approves
if approved:
    # Resume execution
    result = app.invoke(None, config)
```

### Approval Pattern
```python
def needs_approval(state: AgentState) -> bool:
    action = state["pending_action"]
    if action["type"] in ["delete", "send_email"]:
        return True
    if action["confidence"] < 0.8:
        return True
    return False
```

---

## 🔄 Multi-Agent Systems

### Orchestrator Pattern
```python
class OrchestratorState(TypedDict):
    task: str
    agents: list[str]
    results: dict
    final_answer: str

def orchestrator(state: OrchestratorState) -> OrchestratorState:
    """Decide which agent to use."""
    task = state["task"]
    
    if "research" in task.lower():
        return {"agents": ["researcher"]}
    elif "write" in task.lower():
        return {"agents": ["writer"]}
    else:
        return {"agents": ["general"]}

def researcher(state: OrchestratorState) -> OrchestratorState:
    """Research agent."""
    result = research(state["task"])
    return {"results": {**state["results"], "research": result}}

def writer(state: OrchestratorState) -> OrchestratorState:
    """Writing agent."""
    result = write(state["task"], state["results"])
    return {"results": {**state["results"], "writing": result}}
```

### Supervisor Pattern
```python
def supervisor(state: AgentState) -> str:
    """Supervisor decides next agent."""
    prompt = f"""
    You are a supervisor managing agents: researcher, writer, editor.
    Given the task and current results, which agent should work next?
    
    Task: {state["task"]}
    Current results: {state["results"]}
    
    Respond with agent name or 'FINISH'.
    """
    
    response = llm.invoke(prompt)
    return response.content.strip()
```

---

## ❓ Top Interview Questions

### Q1: What is an AI agent?
**Answer:** An AI agent is an LLM augmented with tools, memory, and reasoning capabilities. It can autonomously plan and execute multi-step tasks.

### Q2: Explain the ReAct pattern
**Answer:** ReAct = Reasoning + Acting. The agent alternates between thinking (reasoning about what to do) and acting (executing tools), using observations to inform next steps.

### Q3: What is LangGraph?
**Answer:** LangGraph is a framework for building stateful, multi-actor AI applications as graphs. Nodes are functions, edges are transitions, and state flows through the graph.

### Q4: How do you handle agent failures?
```python
def with_fallback(state):
    try:
        return execute_action(state)
    except Exception as e:
        # Log error
        logger.error(f"Action failed: {e}")
        # Retry or fallback
        return {"status": "error", "message": str(e)}
```

### Q5: When to use agents vs simple RAG?
```
Use RAG when:
- Simple Q&A over documents
- Single retrieval step sufficient

Use Agents when:
- Multi-step reasoning needed
- Tool usage required
- Dynamic decision making
- Complex workflows
```

### Q6: How do you evaluate agents?
```
1. Task completion rate
2. Number of steps to completion
3. Tool usage accuracy
4. Cost (tokens used)
5. Human evaluation
```

### Q7: What is human-in-the-loop?
**Answer:** Pausing agent execution to get human approval for sensitive actions. Implemented using checkpointing and interrupt points.

---

## 💻 Complete Agent Example

```python
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages

# State
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

# Tools
@tool
def search(query: str) -> str:
    """Search for information."""
    return f"Search results for: {query}"

@tool
def calculator(expression: str) -> float:
    """Calculate math expression."""
    return eval(expression)

tools = [search, calculator]

# LLM
llm = ChatOpenAI(model="gpt-4")
llm_with_tools = llm.bind_tools(tools)

# Agent node
def agent(state: AgentState):
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}

# Build graph
graph = StateGraph(AgentState)
graph.add_node("agent", agent)
graph.add_node("tools", ToolNode(tools))

graph.set_entry_point("agent")

graph.add_conditional_edges(
    "agent",
    tools_condition,  # Built-in: checks for tool calls
)
graph.add_edge("tools", "agent")

# Compile
app = graph.compile()

# Run
result = app.invoke({
    "messages": [("user", "What is 25 * 4?")]
})
print(result["messages"][-1].content)
```

---

## ✅ Checklist

- [ ] Understand agent architecture
- [ ] Know ReAct pattern
- [ ] Build LangGraph workflows
- [ ] Implement tools
- [ ] Add memory/persistence
- [ ] Handle human-in-the-loop
- [ ] Build multi-agent systems
- [ ] Implement error handling
