# NLP & Transformers

## Key Concepts

### Text Preprocessing Pipeline
```
lowercase → remove_punct → tokenize → remove_stopwords → stem/lemmatize
```

### Text Representation Evolution
```
One-Hot → Bag of Words → TF-IDF → Word2Vec → Transformer Embeddings
```

### Modern Tokenization
| Method | Used By | Example |
|--------|---------|---------|
| BPE | GPT, LLaMA | "lowest" → ["low", "est"] |
| WordPiece | BERT | "playing" → ["play", "##ing"] |
| SentencePiece | T5 | Language-agnostic |
| tiktoken | OpenAI | Optimized BPE |

### Attention Mechanism
```
Attention(Q, K, V) = softmax(QK^T / √d_k) × V

Q (Query): What am I looking for?
K (Key): What do I contain?
V (Value): What do I return if matched?
```

### Transformer Architecture
```
Input Embedding + Positional Encoding
         ↓
  Multi-Head Self-Attention
         ↓
    Add & LayerNorm
         ↓
   Feed-Forward Network
         ↓
    Add & LayerNorm
         ↓
       Output
```

### BERT vs GPT
| Aspect | BERT | GPT |
|--------|------|-----|
| Type | Encoder-only | Decoder-only |
| Attention | Bidirectional | Causal (left-only) |
| Training | Masked LM | Next token prediction |
| Use Case | Understanding | Generation |

## Top Interview Questions

### Q1: What is the difference between stemming and lemmatization?
Stemming: Rule-based, chops endings ("running" → "run")
Lemmatization: Dictionary-based, finds root ("better" → "good")

### Q2: What is TF-IDF?
Term Frequency × Inverse Document Frequency.
Weights words by importance in document relative to corpus.

### Q3: How does BPE tokenization work?
Iteratively merge most frequent character pairs.
Handles unknown words by breaking into subwords.

### Q4: Explain scaled dot-product attention.
Compute similarity (Q·K), scale by √d_k to stabilize gradients,
apply softmax for weights, multiply by V for output.

### Q5: Why do transformers need positional encoding?
Attention has no inherent position sense.
Sinusoidal encoding adds position information to embeddings.

### Q6: What is multi-head attention?
Multiple attention heads in parallel, each learning different patterns.
Outputs concatenated and projected.

### Q7: BERT vs GPT - when to use which?
BERT: Classification, NER, QA (understanding tasks)
GPT: Text generation, completion, chat (generation tasks)

### Q8: What is the feed-forward network in transformers?
Two linear layers with activation: FFN(x) = ReLU(xW₁)W₂
Typically d_ff = 4 × d_model

### Q9: What is self-attention?
Q, K, V all come from same sequence.
Each position attends to all other positions.

### Q10: How does causal attention differ from bidirectional?
Causal: Can only see past tokens (GPT)
Bidirectional: Can see all tokens (BERT)
