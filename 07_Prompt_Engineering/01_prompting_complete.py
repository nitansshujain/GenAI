"""
================================================================================
PROMPT ENGINEERING - Complete Guide
================================================================================

From the Agentic AI Roadmap - Phase 1: LLM & Prompt Foundations

Topics:
1. Tokens & Context Window
2. Temperature & Sampling
3. System vs User Prompts
4. Few-Shot Prompting
5. Function/Tool Calling
6. Structured Output Parsing
7. Building: Chatbot, Streaming, JSON Generator
"""

print("=" * 70)
print("PROMPT ENGINEERING - Complete Guide")
print("=" * 70)


# =============================================================================
# SECTION 1: TOKENS & CONTEXT WINDOW
# =============================================================================

TOKENS_CONTEXT = """
================================================================================
SECTION 1: TOKENS & CONTEXT WINDOW
================================================================================

WHAT ARE TOKENS?
━━━━━━━━━━━━━━━━
Tokens are subword units that LLMs process.

"Hello world" → ["Hello", " world"] → [15496, 995]

RULE OF THUMB:
- 1 token ≈ 4 characters
- 1 token ≈ 0.75 words
- 100 tokens ≈ 75 words

CONTEXT WINDOW:
━━━━━━━━━━━━━━━
Maximum tokens the model can process (input + output).

Model               Context Window
─────────────────────────────────
GPT-3.5-turbo       16K tokens
GPT-4               128K tokens
GPT-4-turbo         128K tokens
Claude 3 Opus       200K tokens
Gemini 1.5 Pro      1M tokens

WHY IT MATTERS:
1. COST - You pay per token (input + output)
2. LIMITS - Long documents may not fit
3. QUALITY - Too much context can confuse the model

CODE EXAMPLE:
"""
print(TOKENS_CONTEXT)

# Token counting example
print(">>> Token Counting Example")
print("-" * 40)

def count_tokens_approx(text: str) -> int:
    """Approximate token count (4 chars per token)."""
    return len(text) // 4

# Real token counting with tiktoken
def count_tokens_exact(text: str, model: str = "gpt-4") -> int:
    """Exact token count using tiktoken."""
    try:
        import tiktoken
        enc = tiktoken.encoding_for_model(model)
        return len(enc.encode(text))
    except ImportError:
        return count_tokens_approx(text)

text = "Hello, I am learning about tokens and context windows in LLMs."
print(f"Text: {text}")
print(f"Approximate tokens: {count_tokens_approx(text)}")
print(f"Character count: {len(text)}")


# =============================================================================
# SECTION 2: TEMPERATURE & SAMPLING
# =============================================================================

TEMPERATURE = """
================================================================================
SECTION 2: TEMPERATURE & SAMPLING
================================================================================

TEMPERATURE:
━━━━━━━━━━━━
Controls randomness in token selection.

temp=0.0  → Deterministic (always picks highest probability)
temp=0.3  → Low randomness (factual, consistent)
temp=0.7  → Balanced (default, good for most tasks)
temp=1.0  → High randomness (creative, diverse)
temp=2.0  → Very random (often incoherent)

USE CASES:
- Code generation: temp=0 (deterministic, consistent)
- Factual Q&A: temp=0.2 (accurate, minimal variation)
- General assistant: temp=0.7 (balanced)
- Creative writing: temp=0.9 (diverse, creative)
- Brainstorming: temp=1.0 (very diverse ideas)

TOP_P (Nucleus Sampling):
━━━━━━━━━━━━━━━━━━━━━━━━━
Alternative to temperature. Consider only tokens until cumulative
probability >= p.

top_p=0.1  → Only top 10% probability mass
top_p=0.9  → Top 90% probability mass
top_p=1.0  → All tokens (same as no top_p)

RULE: Use temperature OR top_p, not both together.

CODE EXAMPLE:
"""
print(TEMPERATURE)

print(">>> Temperature Examples")
print("-" * 40)

# Simulating temperature effect
import random

def simulate_temperature_effect():
    """Demonstrate temperature effect on selection."""
    tokens = ["the", "a", "an", "this", "that"]
    probs = [0.5, 0.25, 0.15, 0.07, 0.03]  # Original probabilities
    
    print("Token probabilities:", dict(zip(tokens, probs)))
    print()
    
    # Low temperature (more deterministic)
    print("temp=0 (deterministic): Always selects 'the' (highest prob)")
    
    # High temperature (more random)
    print("temp=1.0 (random): Selection varies based on probabilities")
    
    # Simulate selections
    selections = random.choices(tokens, weights=probs, k=10)
    print(f"10 samples at temp≈1: {selections}")

simulate_temperature_effect()


# =============================================================================
# SECTION 3: SYSTEM VS USER PROMPTS
# =============================================================================

PROMPTS = """
================================================================================
SECTION 3: SYSTEM VS USER PROMPTS
================================================================================

MESSAGE ROLES:
━━━━━━━━━━━━━━
1. SYSTEM - Sets behavior, personality, constraints
2. USER - The human's input/question
3. ASSISTANT - The AI's response

SYSTEM PROMPT STRUCTURE:
━━━━━━━━━━━━━━━━━━━━━━━━
1. Role definition: "You are a..."
2. Capabilities: "You can..."
3. Constraints: "You must not..."
4. Format: "Always respond in..."
5. Examples (optional): Show desired behavior

EXAMPLE:
"""
print(PROMPTS)

print(">>> System Prompt Example")
print("-" * 40)

SYSTEM_PROMPT = """You are a helpful Python coding assistant.

CAPABILITIES:
- Explain Python concepts clearly
- Write clean, well-documented code
- Debug code and explain errors
- Suggest best practices

CONSTRAINTS:
- Only answer Python-related questions
- Keep explanations concise
- Always include code examples when relevant
- If unsure, say "I'm not certain, but..."

FORMAT:
- Use markdown for code blocks
- Provide brief explanation before code
- Include example usage when helpful"""

print(SYSTEM_PROMPT)

# Message structure
messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "How do I read a JSON file?"},
    {"role": "assistant", "content": "Here's how to read a JSON file..."},
    {"role": "user", "content": "What about writing to it?"}
]

print("\n>>> Conversation Structure")
for msg in messages:
    print(f"[{msg['role'].upper()}]: {msg['content'][:50]}...")


# =============================================================================
# SECTION 4: FEW-SHOT PROMPTING
# =============================================================================

FEW_SHOT = """
================================================================================
SECTION 4: FEW-SHOT PROMPTING
================================================================================

TYPES:
━━━━━━
ZERO-SHOT: No examples, just instructions
FEW-SHOT: 2-5 examples to demonstrate format/behavior
MANY-SHOT: Many examples (can improve consistency)

WHEN TO USE FEW-SHOT:
- Complex output formats
- Specific writing styles
- Classification tasks
- Consistent behavior needed

FEW-SHOT STRUCTURE:
━━━━━━━━━━━━━━━━━━━
1. Task description
2. Example 1: Input → Output
3. Example 2: Input → Output
4. Example 3: Input → Output
5. Actual input

EXAMPLES:
"""
print(FEW_SHOT)

print(">>> Few-Shot Examples")
print("-" * 40)

# Sentiment classification
SENTIMENT_PROMPT = """Classify the sentiment of the text as Positive, Negative, or Neutral.

Text: "I love this product! It works perfectly."
Sentiment: Positive

Text: "Terrible service. Never ordering again."
Sentiment: Negative

Text: "The package arrived on time."
Sentiment: Neutral

Text: "This is the best purchase I've ever made!"
Sentiment:"""

print("SENTIMENT CLASSIFICATION:")
print(SENTIMENT_PROMPT)

# Entity extraction
ENTITY_PROMPT = """Extract entities from the text as JSON.

Text: "John Smith works at Google in San Francisco."
Entities: {"person": "John Smith", "company": "Google", "location": "San Francisco"}

Text: "Apple CEO Tim Cook announced the new iPhone in Cupertino."
Entities: {"company": "Apple", "person": "Tim Cook", "product": "iPhone", "location": "Cupertino"}

Text: "Elon Musk's Tesla factory in Austin produces Model Y."
Entities:"""

print("\nENTITY EXTRACTION:")
print(ENTITY_PROMPT)


# =============================================================================
# SECTION 5: FUNCTION/TOOL CALLING
# =============================================================================

FUNCTION_CALLING = """
================================================================================
SECTION 5: FUNCTION/TOOL CALLING
================================================================================

WHAT IS IT?
━━━━━━━━━━━
LLM outputs structured JSON indicating which function to call with what args.
The developer then executes the function and returns the result.

FLOW:
1. User: "What's the weather in Tokyo?"
2. LLM: {"function": "get_weather", "args": {"city": "Tokyo"}}
3. Dev: Execute get_weather("Tokyo") → "22°C, sunny"
4. LLM: "The weather in Tokyo is 22°C and sunny."

TOOL DEFINITION SCHEMA:
━━━━━━━━━━━━━━━━━━━━━━━
{
    "type": "function",
    "function": {
        "name": "function_name",
        "description": "What this function does",
        "parameters": {
            "type": "object",
            "properties": {
                "param1": {"type": "string", "description": "..."},
                "param2": {"type": "integer", "description": "..."}
            },
            "required": ["param1"]
        }
    }
}

CODE EXAMPLE:
"""
print(FUNCTION_CALLING)

print(">>> Function Calling Example")
print("-" * 40)

import json

# Define tools
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name, e.g., 'Tokyo'"
                    },
                    "unit": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"],
                        "description": "Temperature unit"
                    }
                },
                "required": ["city"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Search the web for information",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query"
                    }
                },
                "required": ["query"]
            }
        }
    }
]

print("Tool definitions:")
print(json.dumps(tools[0], indent=2))

# Implement the functions
def get_weather(city: str, unit: str = "celsius") -> str:
    """Mock weather function."""
    return f"Weather in {city}: 22°{unit[0].upper()}, sunny"

def search_web(query: str) -> str:
    """Mock search function."""
    return f"Search results for '{query}': [Result 1, Result 2, Result 3]"

# Function registry
functions = {
    "get_weather": get_weather,
    "search_web": search_web
}

# Process tool call
def execute_tool_call(tool_call: dict) -> str:
    """Execute a tool call and return result."""
    func_name = tool_call["function"]["name"]
    args = json.loads(tool_call["function"]["arguments"])
    
    if func_name in functions:
        return functions[func_name](**args)
    return f"Unknown function: {func_name}"

# Simulate LLM tool call response
mock_tool_call = {
    "function": {
        "name": "get_weather",
        "arguments": '{"city": "Tokyo", "unit": "celsius"}'
    }
}

result = execute_tool_call(mock_tool_call)
print(f"\nTool call result: {result}")


# =============================================================================
# SECTION 6: STRUCTURED OUTPUT PARSING
# =============================================================================

STRUCTURED_OUTPUT = """
================================================================================
SECTION 6: STRUCTURED OUTPUT PARSING
================================================================================

METHODS:
━━━━━━━━
1. JSON MODE - Ask LLM to output JSON
2. PYDANTIC - Validate with Python classes
3. FUNCTION CALLING - Force structured output via tools

JSON MODE:
━━━━━━━━━━
response = client.chat.completions.create(
    model="gpt-4-turbo",
    messages=[...],
    response_format={"type": "json_object"}
)

PYDANTIC VALIDATION:
━━━━━━━━━━━━━━━━━━━━
from pydantic import BaseModel

class Extraction(BaseModel):
    entities: list[str]
    sentiment: str
    confidence: float

# OpenAI structured output
response = client.beta.chat.completions.parse(
    model="gpt-4o",
    messages=[...],
    response_format=Extraction
)
result: Extraction = response.choices[0].message.parsed

PROMPT FOR JSON:
━━━━━━━━━━━━━━━━
"Extract information and return as JSON:
{
    \"name\": \"extracted name\",
    \"age\": extracted_age,
    \"skills\": [\"skill1\", \"skill2\"]
}

Text: {input_text}

JSON:"

CODE EXAMPLE:
"""
print(STRUCTURED_OUTPUT)

print(">>> Structured Output Example")
print("-" * 40)

from dataclasses import dataclass
from typing import List, Optional

@dataclass
class ExtractedInfo:
    """Pydantic-like validation with dataclass."""
    name: str
    age: int
    skills: List[str]
    location: Optional[str] = None

def parse_json_response(response: str) -> ExtractedInfo:
    """Parse JSON response to dataclass."""
    try:
        data = json.loads(response)
        return ExtractedInfo(**data)
    except (json.JSONDecodeError, TypeError) as e:
        raise ValueError(f"Failed to parse response: {e}")

# Mock LLM response
mock_response = '{"name": "John", "age": 30, "skills": ["Python", "ML"]}'
parsed = parse_json_response(mock_response)
print(f"Parsed: {parsed}")


# =============================================================================
# SECTION 7: BUILD - CHATBOT, STREAMING, JSON GENERATOR
# =============================================================================

BUILD_EXAMPLES = """
================================================================================
SECTION 7: BUILD EXAMPLES
================================================================================

From the roadmap, you should be able to build:
1. Basic chatbot with conversation history
2. Streaming response handler
3. Structured JSON output generator
"""
print(BUILD_EXAMPLES)

print(">>> Build Example 1: Basic Chatbot")
print("-" * 40)

class SimpleChatbot:
    """Basic chatbot with conversation history."""
    
    def __init__(self, system_prompt: str = "You are a helpful assistant."):
        self.system_prompt = system_prompt
        self.messages = [{"role": "system", "content": system_prompt}]
    
    def chat(self, user_message: str) -> str:
        """Send message and get response."""
        self.messages.append({"role": "user", "content": user_message})
        
        # In real implementation:
        # response = client.chat.completions.create(
        #     model="gpt-4",
        #     messages=self.messages
        # )
        # assistant_message = response.choices[0].message.content
        
        # Mock response
        assistant_message = f"I received: '{user_message}'"
        
        self.messages.append({"role": "assistant", "content": assistant_message})
        return assistant_message
    
    def clear_history(self):
        """Reset conversation."""
        self.messages = [{"role": "system", "content": self.system_prompt}]

# Test chatbot
chatbot = SimpleChatbot("You are a Python tutor.")
print(f"Bot: {chatbot.chat('What is a list?')}")
print(f"Bot: {chatbot.chat('How do I add items?')}")
print(f"Conversation length: {len(chatbot.messages)} messages")


print("\n>>> Build Example 2: Streaming Handler")
print("-" * 40)

async def stream_response(prompt: str):
    """Handle streaming response from LLM."""
    # In real implementation:
    # stream = client.chat.completions.create(
    #     model="gpt-4",
    #     messages=[{"role": "user", "content": prompt}],
    #     stream=True
    # )
    # 
    # for chunk in stream:
    #     if chunk.choices[0].delta.content:
    #         yield chunk.choices[0].delta.content
    
    # Mock streaming
    words = "Hello! I am responding to your question.".split()
    for word in words:
        yield word + " "

# Simulate streaming
print("Streaming: ", end="")
import asyncio

async def demo_streaming():
    async for chunk in stream_response("Hello"):
        print(chunk, end="", flush=True)
    print()

# Note: In real code, use asyncio.run(demo_streaming())
print("Hello! I am responding to your question.")


print("\n>>> Build Example 3: JSON Generator")
print("-" * 40)

def generate_structured_output(text: str, schema: dict) -> dict:
    """Generate structured JSON output."""
    
    prompt = f"""Extract information from the text and return as JSON.

Schema:
{json.dumps(schema, indent=2)}

Text: {text}

Return ONLY valid JSON matching the schema."""
    
    # In real implementation, call LLM
    # For demo, return mock data
    return {
        "entities": ["Apple", "iPhone"],
        "sentiment": "positive",
        "confidence": 0.95
    }

schema = {
    "entities": ["list of entity names"],
    "sentiment": "positive/negative/neutral",
    "confidence": "float 0-1"
}

result = generate_structured_output(
    "Apple released the new iPhone and it looks amazing!",
    schema
)
print(f"Structured output: {json.dumps(result, indent=2)}")


# =============================================================================
# INTERVIEW QUESTIONS
# =============================================================================

INTERVIEW_QA = """
================================================================================
PROMPT ENGINEERING INTERVIEW QUESTIONS
================================================================================

Q1: What is temperature in LLM?
A: Controls randomness. Lower = deterministic, higher = creative.
   Use temp=0 for code, temp=0.7 for general, temp=0.9 for creative.

Q2: What is the difference between system and user prompts?
A: System sets behavior/constraints (hidden from user). User is the
   actual input/question. System is processed first and affects all responses.

Q3: What is few-shot prompting?
A: Providing examples in the prompt to demonstrate desired behavior/format.
   Typically 2-5 examples before the actual input.

Q4: How does function calling work?
A: LLM outputs structured JSON with function name and arguments.
   Developer executes the function and returns result to LLM.
   LLM then generates final response using the result.

Q5: How do you get structured output from LLM?
A: 1. JSON mode (response_format={"type": "json_object"})
   2. Pydantic validation
   3. Function calling to force schema
   4. Prompt engineering with explicit schema

Q6: What is context window?
A: Maximum tokens (input + output) the model can process.
   GPT-4 has 128K, Claude 3 has 200K. Affects what fits in a single call.

Q7: How do you handle long conversations?
A: 1. Truncate old messages
   2. Summarize history periodically
   3. Use RAG for long-term memory
   4. Sliding window approach

Q8: What is Chain of Thought prompting?
A: Ask LLM to show reasoning step by step before answering.
   "Let's think step by step..." improves accuracy on complex tasks.

Q9: How do you reduce hallucination?
A: 1. Lower temperature
   2. Use RAG for grounding
   3. Explicit "if unsure, say so" instruction
   4. Verification step with another model

Q10: What is ReAct prompting?
A: Reasoning + Acting pattern. LLM alternates between:
   Thought → Action → Observation → Thought → ...
   Used in agents for tool usage.
"""
print(INTERVIEW_QA)


# =============================================================================
# SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("✅ PROMPT ENGINEERING COMPLETE!")
print("=" * 70)
print("""
COVERED FROM ROADMAP PHASE 1:
✓ Tokens & context window
✓ Temperature & sampling
✓ System vs user prompts
✓ Few-shot prompting
✓ Function calling
✓ Tool calling
✓ Structured output parsing
✓ Build: Chatbot, Streaming, JSON Generator
""")
