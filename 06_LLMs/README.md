# 🤖 Large Language Models (LLMs)

> Understanding and using LLMs for GenAI applications

---

## 📚 Contents

| File | Topics |
|------|--------|
| `interview_questions.py` | 40+ LLM interview Q&A |

---

## 🔑 Core Concepts

### 1. Tokens
```python
import tiktoken

enc = tiktoken.encoding_for_model("gpt-4")
tokens = enc.encode("Hello, world!")
print(f"Tokens: {tokens}")  # [9906, 11, 1917, 0]
print(f"Count: {len(tokens)}")  # 4

# Rule of thumb: 1 token ≈ 4 characters ≈ 0.75 words
```

### 2. Temperature
```
temp=0.0  → Deterministic (always same output)
temp=0.7  → Balanced (default)
temp=1.0  → More creative/random
temp=2.0  → Very random (may be incoherent)

Use cases:
- Code generation: temp=0
- Creative writing: temp=0.9
- Factual Q&A: temp=0.2
```

### 3. Context Window
```
Model           Context Window
─────────────────────────────
GPT-3.5-turbo   16K tokens
GPT-4           128K tokens
Claude 3        200K tokens
Gemini 1.5      1M tokens
```

### 4. System vs User Prompts
```python
messages = [
    {"role": "system", "content": "You are a helpful coding assistant."},
    {"role": "user", "content": "Write a Python function to sort a list."},
    {"role": "assistant", "content": "Here's a function..."},
    {"role": "user", "content": "Now make it more efficient."}
]
```

---

## 📝 OpenAI API

### Basic Chat Completion
```python
from openai import OpenAI

client = OpenAI()  # Uses OPENAI_API_KEY env var

response = client.chat.completions.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": "You are helpful."},
        {"role": "user", "content": "What is RAG?"}
    ],
    temperature=0.7,
    max_tokens=500
)

print(response.choices[0].message.content)
print(f"Tokens used: {response.usage.total_tokens}")
```

### Streaming
```python
stream = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "Tell me a story"}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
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
                "city": {"type": "string", "description": "City name"}
            },
            "required": ["city"]
        }
    }
}]

response = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "What's the weather in Tokyo?"}],
    tools=tools,
    tool_choice="auto"
)

# Check if model wants to call a function
if response.choices[0].message.tool_calls:
    tool_call = response.choices[0].message.tool_calls[0]
    function_name = tool_call.function.name
    arguments = json.loads(tool_call.function.arguments)
    # Execute function and return result
```

### Structured Output
```python
from pydantic import BaseModel

class Extraction(BaseModel):
    entities: list[str]
    sentiment: str
    confidence: float

response = client.beta.chat.completions.parse(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Apple released new iPhone"}],
    response_format=Extraction
)

result = response.choices[0].message.parsed
print(result.entities)  # ["Apple", "iPhone"]
```

---

## 🧠 Prompting Techniques

### 1. Zero-Shot
```
Classify the sentiment: "I love this product!"
```

### 2. Few-Shot
```
Classify sentiment:
"Great product!" → Positive
"Terrible service" → Negative
"It's okay" → Neutral

"I love this product!" →
```

### 3. Chain of Thought
```
Q: What is 23 × 17?
A: Let me solve step by step:
   23 × 17 = 23 × (10 + 7)
   = 23 × 10 + 23 × 7
   = 230 + 161
   = 391
```

### 4. ReAct Pattern
```
Question: What's the capital of the country where the Eiffel Tower is?

Thought: I need to find where the Eiffel Tower is located.
Action: Search("Eiffel Tower location")
Observation: The Eiffel Tower is in Paris, France.
Thought: Now I need to find the capital of France.
Action: Search("capital of France")
Observation: Paris is the capital of France.
Thought: I have the answer.
Answer: Paris
```

---

## ⚠️ Hallucination

### What is it?
LLM generates false/fabricated information confidently.

### How to reduce:
1. **RAG** - Ground responses in retrieved documents
2. **Lower temperature** - More deterministic
3. **Explicit prompting** - "If unsure, say 'I don't know'"
4. **Verification** - Cross-check with another model
5. **Source citation** - Ask for sources

### Prompt example:
```
Based ONLY on the provided context, answer the question.
If the context doesn't contain the answer, say "I don't have enough information."
Do not make up information.

Context: [retrieved documents]
Question: [user question]
```

---

## ❓ Top Interview Questions

### Q1: How do LLMs generate text?
**Answer:** LLMs predict the next token based on previous tokens. They use a softmax over vocabulary to get probability distribution, then sample (with temperature) to select the next token.

### Q2: What's the difference between GPT and BERT?
```
GPT (Decoder-only):
- Autoregressive (predicts next token)
- Good for: generation, chat

BERT (Encoder-only):
- Bidirectional (sees full context)
- Good for: classification, NER, embeddings
```

### Q3: How does temperature affect output?
**Answer:** Temperature scales the logits before softmax. Higher temp → flatter distribution → more random. Lower temp → sharper distribution → more deterministic.

### Q4: What is top_p (nucleus sampling)?
**Answer:** Instead of considering all tokens, only consider smallest set whose cumulative probability >= p. Typically use EITHER temperature OR top_p, not both.

### Q5: How do you handle context window limits?
```python
# Strategies:
1. Truncate old messages (keep system + recent)
2. Summarize history periodically
3. Use RAG for long documents
4. Sliding window approach
```

### Q6: What are embeddings?
**Answer:** Dense vector representations of text that capture semantic meaning. Similar texts have similar embeddings. Used for semantic search in RAG.

```python
response = client.embeddings.create(
    model="text-embedding-3-small",
    input="Hello world"
)
embedding = response.data[0].embedding  # [0.1, -0.2, ...]
```

### Q7: How do you reduce LLM costs?
```
1. Use smaller models when possible (GPT-3.5 vs GPT-4)
2. Reduce prompt length
3. Cache responses
4. Batch requests
5. Use max_tokens limit
6. Route simple queries to cheaper models
```

### Q8: Explain function calling
**Answer:** LLM outputs structured JSON indicating which function to call with what arguments. Developer executes the function and returns result to LLM for final response.

---

## 🔧 Error Handling

```python
from openai import RateLimitError, APIError
import time

def call_with_retry(func, max_retries=3):
    for attempt in range(max_retries):
        try:
            return func()
        except RateLimitError:
            wait = 2 ** attempt
            print(f"Rate limited. Waiting {wait}s...")
            time.sleep(wait)
        except APIError as e:
            if attempt == max_retries - 1:
                raise
            time.sleep(1)
```

---

## ✅ Checklist

- [ ] Understand tokens and tokenization
- [ ] Know temperature and sampling
- [ ] Use OpenAI API (chat, streaming, functions)
- [ ] Apply prompting techniques (few-shot, CoT)
- [ ] Handle hallucination
- [ ] Implement error handling and retries
- [ ] Optimize for cost
