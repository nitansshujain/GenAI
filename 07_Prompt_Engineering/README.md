# Prompt Engineering

From the Agentic AI Roadmap - Phase 1: LLM & Prompt Foundations

## Key Concepts

### Tokens & Context Window
```
Token: Subword unit processed by LLM
1 token ≈ 4 characters ≈ 0.75 words

Model Context Windows:
- GPT-4: 128K tokens
- Claude 3: 200K tokens
- Gemini 1.5: 1M tokens
```

### Temperature
```
temp=0.0  → Deterministic (code, facts)
temp=0.7  → Balanced (default)
temp=1.0  → Creative (writing)
```

### System vs User Prompts
```python
messages = [
    {"role": "system", "content": "You are a Python tutor..."},
    {"role": "user", "content": "How do I read a file?"},
    {"role": "assistant", "content": "Here's how..."}
]
```

### Few-Shot Prompting
```
Classify sentiment:

"Great product!" → Positive
"Terrible service" → Negative  
"Package arrived" → Neutral

"Best purchase ever!" → [LLM fills in]
```

### Function Calling
```python
tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get weather for a city",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string"}
            },
            "required": ["city"]
        }
    }
}]
```

### Structured Output
```python
# JSON Mode
response = client.chat.completions.create(
    model="gpt-4",
    messages=[...],
    response_format={"type": "json_object"}
)

# Pydantic parsing
from pydantic import BaseModel

class Output(BaseModel):
    entities: list[str]
    sentiment: str
```

## Top Interview Questions

### Q1: What is temperature?
Controls randomness. Lower = deterministic, higher = creative.
Use 0 for code, 0.7 for general, 0.9 for creative.

### Q2: System vs user prompt difference?
System sets behavior/constraints (hidden from user).
User is actual input. System affects all responses.

### Q3: What is few-shot prompting?
Providing 2-5 examples before actual input to demonstrate format/behavior.

### Q4: How does function calling work?
LLM outputs JSON with function name + args.
Developer executes function, returns result.
LLM generates final response with result.

### Q5: How to get structured output?
1. JSON mode
2. Pydantic validation  
3. Function calling
4. Explicit schema in prompt

### Q6: What is Chain of Thought?
Ask LLM to reason step-by-step before answering.
"Let's think step by step..." improves accuracy.

### Q7: How to reduce hallucination?
1. Lower temperature
2. Use RAG for grounding
3. Add "if unsure, say so"
4. Verification step

## Build Examples

1. **Basic Chatbot** - Conversation with history
2. **Streaming Response** - Token-by-token output
3. **JSON Generator** - Structured output extraction
