"""
💬 BUILDING CHATBOTS WITH LANGGRAPH
====================================

Complete guide to building production chatbots using LangGraph.
From simple to advanced patterns.
"""

print("=" * 70)
print("💬 BUILDING CHATBOTS WITH LANGGRAPH")
print("=" * 70)

# =============================================================================
# 1. BASIC CHATBOT STRUCTURE
# =============================================================================

print("\n" + "=" * 70)
print("1. BASIC CHATBOT STRUCTURE")
print("=" * 70)

BASIC_CHATBOT = '''
from typing import TypedDict, Annotated, List
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages

# =================== State Definition ===================

class ChatState(TypedDict):
    """State for chatbot."""
    messages: Annotated[List[dict], add_messages]
    # add_messages automatically handles message history

# =================== Chatbot Node ===================

from openai import OpenAI

client = OpenAI()

def chatbot(state: ChatState) -> dict:
    """Main chatbot node."""
    messages = state["messages"]
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=messages
    )
    
    return {
        "messages": [response.choices[0].message]
    }

# =================== Build Graph ===================

graph = StateGraph(ChatState)
graph.add_node("chatbot", chatbot)
graph.set_entry_point("chatbot")
graph.add_edge("chatbot", END)

app = graph.compile()

# =================== Usage ===================

def chat(user_message: str, history: list = None):
    """Send message to chatbot."""
    history = history or []
    history.append({"role": "user", "content": user_message})
    
    result = app.invoke({"messages": history})
    return result["messages"]

# Example
messages = chat("Hello!")
print(messages[-1]["content"])
'''
print(BASIC_CHATBOT)

# =============================================================================
# 2. CHATBOT WITH MEMORY
# =============================================================================

print("\n" + "=" * 70)
print("2. CHATBOT WITH PERSISTENT MEMORY")
print("=" * 70)

MEMORY_CHATBOT = '''
from langgraph.checkpoint.memory import MemorySaver

# =================== Add Memory ===================

memory = MemorySaver()

app = graph.compile(checkpointer=memory)

# =================== Usage with Thread ID ===================

config = {"configurable": {"thread_id": "user-123"}}

# First message
result = app.invoke(
    {"messages": [{"role": "user", "content": "My name is John"}]},
    config=config
)

# Second message (remembers context!)
result = app.invoke(
    {"messages": [{"role": "user", "content": "What is my name?"}]},
    config=config
)

print(result["messages"][-1]["content"])  # "Your name is John"

# =================== Memory Types ===================

# In-memory (development)
from langgraph.checkpoint.memory import MemorySaver
memory = MemorySaver()

# SQLite (simple persistence)
from langgraph.checkpoint.sqlite import SqliteSaver
memory = SqliteSaver.from_conn_string("chat.db")

# PostgreSQL (production)
from langgraph.checkpoint.postgres import PostgresSaver
memory = PostgresSaver.from_conn_string("postgresql://...")

# Redis (distributed, scalable)
# Custom implementation with Redis backend
'''
print(MEMORY_CHATBOT)

# =============================================================================
# 3. CHATBOT WITH TOOLS
# =============================================================================

print("\n" + "=" * 70)
print("3. CHATBOT WITH TOOLS")
print("=" * 70)

TOOLS_CHATBOT = '''
from typing import TypedDict, Annotated, List
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
import json

# =================== Define Tools ===================

def search_products(query: str, category: str = None) -> str:
    """Search for products in the catalog."""
    # Simulated search
    return json.dumps([
        {"name": "Product A", "price": 99.99},
        {"name": "Product B", "price": 149.99}
    ])

def get_order_status(order_id: str) -> str:
    """Get status of an order."""
    return json.dumps({
        "order_id": order_id,
        "status": "shipped",
        "eta": "2024-01-15"
    })

def create_support_ticket(issue: str, priority: str = "normal") -> str:
    """Create a support ticket."""
    return json.dumps({
        "ticket_id": "TKT-12345",
        "status": "created",
        "message": f"Ticket created for: {issue}"
    })

tools = [search_products, get_order_status, create_support_ticket]

# =================== State with Tool Support ===================

class AgentState(TypedDict):
    messages: Annotated[List[dict], add_messages]

# =================== Agent Node ===================

from openai import OpenAI

client = OpenAI()

def agent(state: AgentState) -> dict:
    """Agent that can use tools."""
    messages = state["messages"]
    
    # Convert tools to OpenAI format
    tool_schemas = []
    for tool in tools:
        tool_schemas.append({
            "type": "function",
            "function": {
                "name": tool.__name__,
                "description": tool.__doc__,
                "parameters": {
                    "type": "object",
                    "properties": {},  # Add proper schemas
                }
            }
        })
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=messages,
        tools=tool_schemas if tool_schemas else None
    )
    
    return {"messages": [response.choices[0].message]}

# =================== Build Graph ===================

def should_continue(state: AgentState) -> str:
    """Check if agent wants to use tools."""
    last_message = state["messages"][-1]
    
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    return END

# Tool executor
tool_node = ToolNode(tools)

# Build graph
graph = StateGraph(AgentState)
graph.add_node("agent", agent)
graph.add_node("tools", tool_node)

graph.set_entry_point("agent")
graph.add_conditional_edges("agent", should_continue)
graph.add_edge("tools", "agent")

app = graph.compile()

# =================== Usage ===================

result = app.invoke({
    "messages": [
        {"role": "user", "content": "What's the status of order ORD-123?"}
    ]
})
'''
print(TOOLS_CHATBOT)

# =============================================================================
# 4. CHATBOT WITH ROUTING
# =============================================================================

print("\n" + "=" * 70)
print("4. CHATBOT WITH INTENT ROUTING")
print("=" * 70)

ROUTING_CHATBOT = '''
from enum import Enum

class Intent(str, Enum):
    SALES = "sales"
    SUPPORT = "support"
    GENERAL = "general"
    ESCALATE = "escalate"

# =================== Extended State ===================

class RoutedChatState(TypedDict):
    messages: Annotated[List[dict], add_messages]
    intent: str
    confidence: float

# =================== Intent Classifier ===================

def classify_intent(state: RoutedChatState) -> dict:
    """Classify user intent."""
    last_message = state["messages"][-1]["content"]
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": """Classify intent into:
            - sales: Product questions, pricing, purchasing
            - support: Issues, complaints, technical help
            - general: Greetings, chitchat
            - escalate: Angry customer, complex issues
            
            Return JSON: {"intent": "...", "confidence": 0.0-1.0}"""},
            {"role": "user", "content": last_message}
        ],
        response_format={"type": "json_object"}
    )
    
    result = json.loads(response.choices[0].message.content)
    return {
        "intent": result["intent"],
        "confidence": result["confidence"]
    }

# =================== Specialized Handlers ===================

def sales_handler(state: RoutedChatState) -> dict:
    """Handle sales queries."""
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a sales assistant. Be helpful and persuasive."},
            *state["messages"]
        ]
    )
    return {"messages": [response.choices[0].message]}

def support_handler(state: RoutedChatState) -> dict:
    """Handle support queries."""
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a support agent. Be empathetic and solution-focused."},
            *state["messages"]
        ]
    )
    return {"messages": [response.choices[0].message]}

def general_handler(state: RoutedChatState) -> dict:
    """Handle general queries."""
    response = client.chat.completions.create(
        model="gpt-4",
        messages=state["messages"]
    )
    return {"messages": [response.choices[0].message]}

def escalate_handler(state: RoutedChatState) -> dict:
    """Escalate to human."""
    return {
        "messages": [{
            "role": "assistant",
            "content": "I understand your concern. Let me connect you with a human agent who can better assist you. Please hold for a moment."
        }]
    }

# =================== Router Function ===================

def route_by_intent(state: RoutedChatState) -> str:
    """Route to appropriate handler based on intent."""
    intent = state.get("intent", "general")
    confidence = state.get("confidence", 0.5)
    
    # Low confidence → escalate
    if confidence < 0.6:
        return "escalate"
    
    return intent

# =================== Build Graph ===================

graph = StateGraph(RoutedChatState)

# Add nodes
graph.add_node("classify", classify_intent)
graph.add_node("sales", sales_handler)
graph.add_node("support", support_handler)
graph.add_node("general", general_handler)
graph.add_node("escalate", escalate_handler)

# Set entry point
graph.set_entry_point("classify")

# Add routing
graph.add_conditional_edges(
    "classify",
    route_by_intent,
    {
        "sales": "sales",
        "support": "support",
        "general": "general",
        "escalate": "escalate"
    }
)

# All handlers end
for handler in ["sales", "support", "general", "escalate"]:
    graph.add_edge(handler, END)

app = graph.compile()
'''
print(ROUTING_CHATBOT)

# =============================================================================
# 5. CHATBOT WITH RAG
# =============================================================================

print("\n" + "=" * 70)
print("5. CHATBOT WITH RAG (Knowledge Base)")
print("=" * 70)

RAG_CHATBOT = '''
# =================== RAG State ===================

class RAGChatState(TypedDict):
    messages: Annotated[List[dict], add_messages]
    context: List[str]
    needs_retrieval: bool

# =================== Retrieval Check ===================

def check_retrieval_need(state: RAGChatState) -> dict:
    """Check if retrieval is needed."""
    last_message = state["messages"][-1]["content"]
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": """Does this query need information 
            from our knowledge base? Answer 'yes' or 'no'.
            
            Knowledge base contains: product info, policies, FAQs"""},
            {"role": "user", "content": last_message}
        ]
    )
    
    needs_retrieval = "yes" in response.choices[0].message.content.lower()
    return {"needs_retrieval": needs_retrieval}

# =================== Retriever ===================

def retrieve_context(state: RAGChatState) -> dict:
    """Retrieve relevant documents."""
    query = state["messages"][-1]["content"]
    
    # Get embedding
    embedding_response = client.embeddings.create(
        model="text-embedding-3-small",
        input=query
    )
    query_embedding = embedding_response.data[0].embedding
    
    # Search vector database (example with ChromaDB)
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )
    
    return {"context": results["documents"][0]}

# =================== Generate with Context ===================

def generate_response(state: RAGChatState) -> dict:
    """Generate response using context."""
    context = state.get("context", [])
    context_str = "\\n".join(context) if context else "No additional context."
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": f"""You are a helpful assistant.
            
Use this context to answer:
{context_str}

If the context doesn't help, use your general knowledge.
Always be accurate and helpful."""},
            *state["messages"]
        ]
    )
    
    return {"messages": [response.choices[0].message]}

# =================== Build RAG Graph ===================

def route_retrieval(state: RAGChatState) -> str:
    """Decide whether to retrieve."""
    if state.get("needs_retrieval", False):
        return "retrieve"
    return "generate"

graph = StateGraph(RAGChatState)

graph.add_node("check", check_retrieval_need)
graph.add_node("retrieve", retrieve_context)
graph.add_node("generate", generate_response)

graph.set_entry_point("check")
graph.add_conditional_edges(
    "check",
    route_retrieval,
    {"retrieve": "retrieve", "generate": "generate"}
)
graph.add_edge("retrieve", "generate")
graph.add_edge("generate", END)

app = graph.compile()
'''
print(RAG_CHATBOT)

# =============================================================================
# 6. PRODUCTION PATTERNS
# =============================================================================

print("\n" + "=" * 70)
print("6. PRODUCTION CHATBOT PATTERNS")
print("=" * 70)

PRODUCTION = '''
# =================== Error Handling ===================

def safe_agent(state: ChatState) -> dict:
    """Agent with error handling."""
    try:
        return agent(state)
    except Exception as e:
        return {
            "messages": [{
                "role": "assistant",
                "content": "I encountered an error. Please try again or contact support."
            }]
        }

# =================== Rate Limiting ===================

from functools import wraps
import time

class RateLimiter:
    def __init__(self, calls_per_minute: int):
        self.calls_per_minute = calls_per_minute
        self.calls = []
    
    def check(self) -> bool:
        now = time.time()
        self.calls = [c for c in self.calls if now - c < 60]
        
        if len(self.calls) >= self.calls_per_minute:
            return False
        
        self.calls.append(now)
        return True

rate_limiter = RateLimiter(calls_per_minute=10)

def rate_limited_agent(state: ChatState) -> dict:
    if not rate_limiter.check():
        return {
            "messages": [{
                "role": "assistant",
                "content": "Too many requests. Please wait a moment."
            }]
        }
    return agent(state)

# =================== Logging & Monitoring ===================

import logging

logger = logging.getLogger(__name__)

def monitored_agent(state: ChatState) -> dict:
    """Agent with logging."""
    start = time.time()
    
    logger.info(f"Processing message: {state['messages'][-1]['content'][:50]}...")
    
    result = agent(state)
    
    duration = time.time() - start
    logger.info(f"Response generated in {duration:.2f}s")
    
    # Track metrics
    metrics.record("chat_latency", duration)
    metrics.increment("chat_messages")
    
    return result

# =================== Guardrails ===================

def content_filter(state: ChatState) -> dict:
    """Filter inappropriate content."""
    last_message = state["messages"][-1]["content"]
    
    # Check for blocked content
    blocked_patterns = ["password", "credit card", "ssn"]
    
    for pattern in blocked_patterns:
        if pattern in last_message.lower():
            return {
                "messages": [{
                    "role": "assistant",
                    "content": "I cannot help with that request. Please contact support for sensitive matters."
                }]
            }
    
    return agent(state)

# =================== Streaming Response ===================

async def stream_agent(state: ChatState):
    """Stream responses for better UX."""
    messages = state["messages"]
    
    stream = await client.chat.completions.create(
        model="gpt-4",
        messages=messages,
        stream=True
    )
    
    full_response = ""
    async for chunk in stream:
        if chunk.choices[0].delta.content:
            content = chunk.choices[0].delta.content
            full_response += content
            yield content  # Stream to client
    
    return {"messages": [{"role": "assistant", "content": full_response}]}
'''
print(PRODUCTION)

# =============================================================================
# 7. INTERVIEW QUESTIONS
# =============================================================================

print("\n" + "=" * 70)
print("7. CHATBOT INTERVIEW QUESTIONS")
print("=" * 70)

QUESTIONS = """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1: How do you handle conversation memory in a chatbot?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
1. FULL HISTORY: Pass all messages (expensive, limited)
2. SLIDING WINDOW: Keep last N messages
3. SUMMARY MEMORY: Summarize old messages
4. PERSISTENT MEMORY: Store in database (PostgreSQL, Redis)
5. LANGGRAPH CHECKPOINTER: Built-in state persistence

Best practice: Combine sliding window + summary for context.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q2: How do you implement intent routing?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
1. CLASSIFIER NODE: LLM classifies intent with confidence
2. CONDITIONAL EDGES: Route based on intent
3. SPECIALIZED HANDLERS: Different agents per intent
4. FALLBACK: Escalate if confidence low

LangGraph enables this with conditional edges and state.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q3: How do you handle tool failures in a chatbot?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
1. TRY-EXCEPT: Catch errors in tool execution
2. RETRY LOGIC: Retry with exponential backoff
3. FALLBACK: Return error message to agent
4. GRACEFUL DEGRADATION: Continue without tool if possible

The agent should see the error and can:
- Try a different tool
- Ask user for more info
- Escalate to human
"""
print(QUESTIONS)

print("\n" + "=" * 70)
print("✅ LangGraph Chatbot Guide Complete!")
print("=" * 70)
