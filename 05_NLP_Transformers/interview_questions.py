"""
Transformers & Attention - Interview Questions & Answers
=========================================================

40 questions covering the most critical topic for GenAI interviews!
"""

TRANSFORMER_INTERVIEW_QA = """
================================================================================
ATTENTION MECHANISM - Interview Questions
================================================================================

Q1: What is attention in simple terms?
--------------------------------------------------------------------------------
A: Attention allows models to focus on relevant parts of input when 
   producing output.

   Instead of processing all input equally, attention:
   1. Computes relevance scores for each input position
   2. Creates weighted combination based on relevance
   3. Focuses on what matters for current task
   
   Like reading a paragraph to answer a question - you focus on 
   relevant sentences, not every word equally.

================================================================================

Q2: Explain Query, Key, Value (Q, K, V) in attention.
--------------------------------------------------------------------------------
A: 
   QUERY (Q): "What am I looking for?"
   KEY (K): "What does each position contain?"
   VALUE (V): "What information does each position provide?"
   
   Process:
   1. Compare Query with all Keys → get similarity scores
   2. Convert to weights (softmax)
   3. Weighted sum of Values
   
   Real-world analogy - Library search:
   - Query: Your search term ("machine learning")
   - Key: Book titles and descriptions
   - Value: The actual book content
   
   Similarity(Q, K) determines how much of V to use.

================================================================================

Q3: What is the attention formula?
--------------------------------------------------------------------------------
A: Attention(Q, K, V) = softmax(Q × K^T / √d_k) × V

   Steps:
   1. Q × K^T: Compute similarity scores (all queries vs all keys)
   2. / √d_k: Scale to prevent large values
   3. softmax: Convert to probabilities (attention weights)
   4. × V: Weighted sum of values
   
   ```python
   def attention(Q, K, V):
       d_k = K.shape[-1]
       scores = Q @ K.T / np.sqrt(d_k)
       weights = softmax(scores)
       output = weights @ V
       return output
   ```

================================================================================

Q4: Why divide by √d_k (square root of dimension)?
--------------------------------------------------------------------------------
A: For numerical stability.

   Problem:
   - Dot products can be very large when d_k is large
   - Large values push softmax to extremes (near 0 or 1)
   - Extreme softmax → tiny gradients → poor learning
   
   Solution:
   - Scale by √d_k keeps variance consistent
   - softmax operates in reasonable range
   - Gradients flow properly
   
   Math intuition:
   - If Q and K have variance 1, dot product has variance d_k
   - Dividing by √d_k gives variance 1

================================================================================

Q5: What is self-attention?
--------------------------------------------------------------------------------
A: Attention where Q, K, V all come from the same sequence.

   Each position attends to ALL positions in the sequence:
   - "The" attends to ["The", "cat", "sat"]
   - "cat" attends to ["The", "cat", "sat"]
   - "sat" attends to ["The", "cat", "sat"]
   
   This allows every word to gather information from every other word.
   That's why transformers are so good at understanding context!
   
   Contrast with cross-attention:
   - Q from one sequence
   - K, V from another sequence
   - Used in encoder-decoder models

================================================================================

Q6: What is multi-head attention?
--------------------------------------------------------------------------------
A: Run multiple attention operations in parallel.

   Why multiple heads?
   - Each head can learn different relationship types
   - Head 1: Syntax relationships
   - Head 2: Semantic relationships
   - Head 3: Positional relationships
   
   Process:
   1. Project Q, K, V with different weights for each head
   2. Run attention for each head
   3. Concatenate outputs
   4. Final linear projection
   
   ```
   MultiHead(Q, K, V) = Concat(head_1, ..., head_h) × W_O
   where head_i = Attention(Q×W_Q_i, K×W_K_i, V×W_V_i)
   ```

   Typical: 8-12 heads for base models, 96+ for large models.

================================================================================

Q7: What is masked (causal) attention?
--------------------------------------------------------------------------------
A: Attention where each position can only see previous positions.

   Used in decoder/generation (GPT):
   - When predicting word 5, can only see words 1-4
   - Prevents "cheating" by looking at future
   
   Implementation:
   - Add -infinity to future positions before softmax
   - Softmax(-inf) = 0
   
   ```
   Mask:        After masking:
     T c s         T   c   s
   T 1 0 0       T 0.5 -∞  -∞
   c 1 1 0       c 0.3 0.2 -∞
   s 1 1 1       s 0.2 0.3 0.5
   ```

================================================================================

Q8: What is cross-attention?
--------------------------------------------------------------------------------
A: Attention where Q comes from one sequence, K and V from another.

   Used in encoder-decoder models (T5, BART):
   - Decoder queries attend to encoder outputs
   - Allows decoder to use encoded information
   
   Example in translation:
   - Encoder processes "Hello world"
   - Decoder generating "Bonjour"
   - Cross-attention lets decoder look at encoder states

================================================================================

Q9: What is the complexity of self-attention?
--------------------------------------------------------------------------------
A: O(n² × d) where n = sequence length, d = dimension.

   The n² comes from:
   - Computing attention scores for all pairs
   - n queries × n keys = n² scores
   
   This limits context length:
   - n = 512: Manageable
   - n = 100,000: Very expensive!
   
   Solutions:
   - Sparse attention
   - Linear attention
   - Sliding window attention
   - FlashAttention (memory efficient)

================================================================================

Q10: What is positional encoding and why is it needed?
--------------------------------------------------------------------------------
A: Transformers have no inherent sense of position!

   Unlike RNNs that process sequentially, transformers process all 
   positions in parallel. Without position info, "dog bites man" = 
   "man bites dog".
   
   Original solution (sinusoidal):
   PE(pos, 2i) = sin(pos / 10000^(2i/d))
   PE(pos, 2i+1) = cos(pos / 10000^(2i/d))
   
   Modern approaches:
   - Learned positional embeddings (BERT, GPT)
   - Rotary Position Embedding (RoPE) - in LLaMA, GPT-NeoX
   - ALiBi - linear bias based on distance

================================================================================

Q11: What are the components of a Transformer encoder layer?
--------------------------------------------------------------------------------
A: Each layer has two sub-layers:

   1. Multi-Head Self-Attention
   2. Feed-Forward Network (FFN)
   
   Plus:
   - Residual connections around each sub-layer
   - Layer normalization
   
   ```
   Input
     │
     ├──────────────────────┐
     ↓                      │
   Multi-Head Attention     │
     │                      │
     ↓                      │
   Add & Normalize ←────────┘
     │
     ├──────────────────────┐
     ↓                      │
   Feed-Forward Network     │
     │                      │
     ↓                      │
   Add & Normalize ←────────┘
     │
   Output
   ```

================================================================================

Q12: What is the Feed-Forward Network (FFN) in transformers?
--------------------------------------------------------------------------------
A: Two linear layers with activation in between.

   FFN(x) = Linear₂(activation(Linear₁(x)))
   
   Typical dimensions:
   - d_model = 768 (BERT-base)
   - d_ff = 3072 (4× expansion)
   
   Purpose:
   - Process each position independently
   - Add non-linearity
   - Increase model capacity
   
   ```python
   class FFN(nn.Module):
       def __init__(self, d_model, d_ff):
           self.linear1 = nn.Linear(d_model, d_ff)
           self.linear2 = nn.Linear(d_ff, d_model)
           self.activation = nn.GELU()
       
       def forward(self, x):
           return self.linear2(self.activation(self.linear1(x)))
   ```

================================================================================

Q13: What is Layer Normalization and why use it in transformers?
--------------------------------------------------------------------------------
A: Normalizes across features (not batch like BatchNorm).

   LayerNorm:
   - Normalize each sample independently
   - Mean and variance computed across features
   
   Why LayerNorm for transformers:
   - Works with variable sequence lengths
   - Independent of batch size
   - Better for autoregressive generation
   
   ```
   BatchNorm: Normalize across batch (column-wise)
   LayerNorm: Normalize across features (row-wise)
   
            Feature 1  Feature 2  Feature 3
   Sample 1    x          x          x      ← LayerNorm
   Sample 2    x          x          x
               ↑
            BatchNorm
   ```

================================================================================

Q14: What is Pre-LN vs Post-LN?
--------------------------------------------------------------------------------
A: Where to place Layer Normalization.

   POST-LN (Original):
   x → Attention → Add(x) → LayerNorm
   
   PRE-LN (Modern):
   x → LayerNorm → Attention → Add(x)
   
   Pre-LN advantages:
   - More stable training
   - Better gradient flow
   - Used in GPT-2, GPT-3, most modern LLMs

================================================================================

Q15: What is the difference between encoder and decoder?
--------------------------------------------------------------------------------
A: 
   ENCODER:
   - Bidirectional attention (see all tokens)
   - Used for understanding
   - Output: Contextualized representations
   - Example: BERT
   
   DECODER:
   - Causal/masked attention (only see past)
   - Used for generation
   - Output: Next token probabilities
   - Example: GPT
   
   ENCODER-DECODER:
   - Encoder processes input
   - Decoder generates output with cross-attention
   - Example: T5, BART
   
   ```
   Encoder-only:  [CLS] The cat sat [SEP] → Classification
   Decoder-only:  The cat → sat → on → ...  (generate)
   Encoder-Decoder:  [Translate] Hello → Bonjour
   ```

================================================================================

Q16: What is BERT?
--------------------------------------------------------------------------------
A: Bidirectional Encoder Representations from Transformers.

   Key features:
   - Encoder-only architecture
   - Bidirectional context (sees left AND right)
   - Pre-trained with MLM and NSP
   
   Pre-training tasks:
   1. MLM (Masked Language Modeling):
      - Mask 15% of tokens
      - Predict masked tokens
   
   2. NSP (Next Sentence Prediction):
      - Given two sentences, predict if second follows first
      - Discontinued in later models (RoBERTa)
   
   Use cases:
   - Classification
   - NER
   - Question answering
   - Sentence embeddings

================================================================================

Q17: What is GPT?
--------------------------------------------------------------------------------
A: Generative Pre-trained Transformer.

   Key features:
   - Decoder-only architecture
   - Causal attention (only sees past)
   - Autoregressive generation
   
   Pre-training:
   - Next token prediction
   - Maximize P(token | previous tokens)
   
   GPT evolution:
   - GPT-1: 117M params
   - GPT-2: 1.5B params
   - GPT-3: 175B params
   - GPT-4: ~1.8T params (rumored)
   
   Use cases:
   - Text generation
   - Chat
   - Completion
   - Few-shot learning

================================================================================

Q18: What is the difference between BERT and GPT?
--------------------------------------------------------------------------------
A: 
   | Feature          | BERT              | GPT               |
   |------------------|-------------------|-------------------|
   | Architecture     | Encoder-only      | Decoder-only      |
   | Attention        | Bidirectional     | Causal (left only)|
   | Training         | MLM + NSP         | Next token pred   |
   | Best for         | Understanding     | Generation        |
   | Use case         | Classification    | Chat, completion  |
   | Context access   | Full sequence     | Previous tokens   |

================================================================================

Q19: What is tokenization?
--------------------------------------------------------------------------------
A: Converting text to sequence of tokens (integers).

   Types:
   1. WORD-LEVEL: Each word is a token
      - Large vocabulary
      - OOV (out of vocabulary) problem
   
   2. CHARACTER-LEVEL: Each character is a token
      - Small vocabulary
      - Very long sequences
   
   3. SUBWORD (BPE, WordPiece, SentencePiece):
      - Balance between word and character
      - Handles rare words
      - Most common for LLMs
   
   ```
   Word-level:  "unhappiness" → ["unhappiness"]
   Subword:     "unhappiness" → ["un", "happiness"] or ["un", "hap", "pi", "ness"]
   Character:   "unhappiness" → ["u", "n", "h", "a", ...]
   ```

================================================================================

Q20: What is BPE (Byte Pair Encoding)?
--------------------------------------------------------------------------------
A: Subword tokenization algorithm.

   Process:
   1. Start with character vocabulary
   2. Find most frequent pair of tokens
   3. Merge that pair into new token
   4. Repeat until vocabulary size reached
   
   Example:
   ```
   Initial: ['l', 'o', 'w', 'e', 'r', ...]
   Frequent pair: 'l', 'o' → merge to 'lo'
   Next: 'lo', 'w' → merge to 'low'
   ...
   ```

   Advantage:
   - Handles rare/unknown words
   - Efficient encoding of common patterns
   - Used by GPT, RoBERTa

================================================================================

Q21: What is the context window/length?
--------------------------------------------------------------------------------
A: Maximum number of tokens a model can process at once.

   Examples:
   - BERT: 512 tokens
   - GPT-3: 4,096 tokens
   - GPT-4: 8,192 / 32,768 / 128,000 tokens
   - Claude: 100,000+ tokens
   
   Limitations:
   - Attention is O(n²) in sequence length
   - Memory grows quadratically
   
   Solutions for longer context:
   - Sparse attention
   - Sliding window
   - Retrieval augmentation (RAG)

================================================================================

Q22: What is the temperature parameter in text generation?
--------------------------------------------------------------------------------
A: Controls randomness in sampling.

   Low temperature (0.0 - 0.3):
   - More deterministic
   - Picks highest probability tokens
   - Good for: Factual answers, code
   
   High temperature (0.7 - 1.0+):
   - More random/creative
   - Samples from distribution
   - Good for: Creative writing, brainstorming
   
   ```python
   # Implementation
   def sample_with_temperature(logits, temperature):
       scaled_logits = logits / temperature
       probs = softmax(scaled_logits)
       return np.random.choice(len(probs), p=probs)
   ```

================================================================================

Q23: What is top-k and top-p sampling?
--------------------------------------------------------------------------------
A: Methods to balance quality and diversity in generation.

   TOP-K:
   - Only sample from top k most likely tokens
   - Fixed number of candidates
   - Problem: k that works for some contexts may not work for others
   
   TOP-P (Nucleus Sampling):
   - Sample from smallest set of tokens with cumulative probability ≥ p
   - Dynamic number of candidates
   - Adapts to context
   
   ```
   Probs: [0.5, 0.2, 0.1, 0.1, 0.05, 0.05]
   Top-3: Sample from first 3 tokens
   Top-p=0.9: Sample from tokens until cumulative prob ≥ 0.9
   ```

================================================================================

Q24: What is autoregressive generation?
--------------------------------------------------------------------------------
A: Generating tokens one at a time, using previous tokens as context.

   ```
   Input: "The cat"
   Step 1: P(next | "The cat") → "sat"
   Step 2: P(next | "The cat sat") → "on"
   Step 3: P(next | "The cat sat on") → "the"
   ...
   ```

   All GPT-style models are autoregressive.

================================================================================

Q25: What is KV-cache?
--------------------------------------------------------------------------------
A: Optimization for autoregressive generation.

   Problem:
   - Each new token needs attention over all previous tokens
   - Without cache: Recompute K, V for all previous tokens each time
   
   Solution:
   - Cache K, V tensors for previous tokens
   - Only compute K, V for new token
   - Dramatically speeds up generation
   
   Memory impact:
   - KV-cache can be huge for long sequences
   - Trade-off between speed and memory

================================================================================

Q26: What is FlashAttention?
--------------------------------------------------------------------------------
A: Memory-efficient attention algorithm.

   Problems with standard attention:
   - Stores full n×n attention matrix
   - Slow due to memory bandwidth
   
   FlashAttention:
   - Computes attention in blocks
   - Never materializes full attention matrix
   - 2-4x faster, uses much less memory
   
   Enables:
   - Longer sequences
   - Larger batch sizes
   - Training bigger models

================================================================================

Q27: What is model parallelism?
--------------------------------------------------------------------------------
A: Splitting model across multiple devices.

   Types:
   1. DATA PARALLELISM:
      - Same model on each device
      - Different data batches
      - Sync gradients
   
   2. TENSOR PARALLELISM:
      - Split layers across devices
      - e.g., split attention heads
   
   3. PIPELINE PARALLELISM:
      - Different layers on different devices
      - Micro-batching for efficiency
   
   LLM training uses combination of all three.

================================================================================

Q28: What is the difference between pre-training and fine-tuning?
--------------------------------------------------------------------------------
A: 
   PRE-TRAINING:
   - Train on massive unlabeled data
   - Learn general language understanding
   - Self-supervised (next token, MLM)
   - Extremely expensive (millions of dollars)
   
   FINE-TUNING:
   - Adapt pre-trained model to specific task
   - Use smaller labeled dataset
   - Supervised learning
   - Much cheaper

================================================================================

Q29: What are some transformer efficiency improvements?
--------------------------------------------------------------------------------
A: 
   ATTENTION OPTIMIZATIONS:
   - FlashAttention (memory efficient)
   - Multi-Query Attention (shared K, V heads)
   - Grouped Query Attention (GQA)
   - Sparse attention patterns
   
   ARCHITECTURE:
   - Mixture of Experts (MoE)
   - Smaller model + retrieval
   
   INFERENCE:
   - KV-cache
   - Speculative decoding
   - Quantization (4-bit, 8-bit)
   - Distillation

================================================================================

Q30: What is Mixture of Experts (MoE)?
--------------------------------------------------------------------------------
A: Architecture where only subset of parameters are active.

   Structure:
   - Multiple "expert" networks
   - Router network selects which experts to use
   - Only active experts compute
   
   Benefits:
   - Larger total parameters
   - Same compute cost per token
   - Better scaling
   
   Examples:
   - Switch Transformer
   - Mixtral (Mistral MoE)
   - GPT-4 (rumored to be MoE)

================================================================================

Q31: What is the difference between BERT and RoBERTa?
--------------------------------------------------------------------------------
A: RoBERTa is an improved BERT:

   Changes:
   - Removed Next Sentence Prediction
   - Larger batch sizes
   - Longer training
   - Dynamic masking (different masks each epoch)
   - More training data
   
   Result: Better performance on all benchmarks.

================================================================================

Q32: What is instruction tuning?
--------------------------------------------------------------------------------
A: Fine-tuning to follow instructions.

   Process:
   - Collect instruction-response pairs
   - Fine-tune on following instructions
   
   Examples:
   - InstructGPT
   - FLAN
   - Alpaca
   
   Result: Model that can follow diverse instructions
   instead of just predicting next token.

================================================================================

Q33: What is RLHF?
--------------------------------------------------------------------------------
A: Reinforcement Learning from Human Feedback.

   Process:
   1. Collect human preferences (which response is better)
   2. Train reward model on preferences
   3. Fine-tune LLM using reward model as signal
   
   Steps:
   1. SFT (Supervised Fine-Tuning) on demonstrations
   2. Train reward model
   3. PPO (Proximal Policy Optimization) to maximize reward
   
   Used in: ChatGPT, Claude, etc.

================================================================================

Q34: What is the Transformer model size formula?
--------------------------------------------------------------------------------
A: Approximate parameter count:

   Embedding: V × d (vocabulary × dimension)
   Attention: 4 × L × d² (Q, K, V, Output projections)
   FFN: 2 × L × d × 4d (two linear layers with 4x expansion)
   
   Total ≈ V×d + L×(4d² + 8d²) = V×d + 12×L×d²
   
   Example (GPT-3 175B):
   - d = 12288
   - L = 96 layers
   - V = 50257
   
   Most parameters are in:
   - FFN (about 66%)
   - Attention (about 33%)

================================================================================

Q35: What is LoRA?
--------------------------------------------------------------------------------
A: Low-Rank Adaptation - efficient fine-tuning method.

   Instead of updating all weights:
   - Add small low-rank matrices
   - W_new = W_original + B×A
   - A and B are much smaller than W
   
   Benefits:
   - Fine-tune with fewer parameters (0.1-1%)
   - Multiple adapters for different tasks
   - Easy to merge back into original
   
   Used in most LLM fine-tuning today.

================================================================================

Q36: What makes transformers better than RNNs?
--------------------------------------------------------------------------------
A: 
   1. PARALLELIZATION:
      - RNN: Sequential (slow)
      - Transformer: All positions in parallel (fast)
   
   2. LONG-RANGE DEPENDENCIES:
      - RNN: Information degrades over distance
      - Transformer: Direct connection between any positions
   
   3. ATTENTION INTERPRETABILITY:
      - Can visualize what model focuses on
   
   4. SCALABILITY:
      - Transformers scale better with data and compute

================================================================================

Q37: What is ALiBi (Attention with Linear Biases)?
--------------------------------------------------------------------------------
A: Position encoding method for length generalization.

   Instead of adding position embeddings:
   - Add linear bias to attention scores based on distance
   - Closer tokens get less penalty
   
   Benefits:
   - Can generalize to longer sequences than trained on
   - No learned position embeddings needed
   
   Used in: BLOOM, MPT, Falcon

================================================================================

Q38: What is Rotary Position Embedding (RoPE)?
--------------------------------------------------------------------------------
A: Position encoding that rotates embeddings based on position.

   How it works:
   - Apply rotation matrix based on position
   - Rotation encodes relative position in dot product
   
   Benefits:
   - Captures relative positions naturally
   - Better extrapolation to longer sequences
   
   Used in: LLaMA, GPT-NeoX, PaLM

================================================================================

Q39: What is the difference between sparse and dense attention?
--------------------------------------------------------------------------------
A: 
   DENSE ATTENTION:
   - Every token attends to every token
   - O(n²) complexity
   - Used in original transformer
   
   SPARSE ATTENTION:
   - Only attend to subset of positions
   - Local window + global tokens
   - O(n) or O(n log n)
   
   Examples:
   - Longformer: Local + global tokens
   - BigBird: Random + local + global
   - Sparse Transformer: Fixed patterns

================================================================================

Q40: How would you explain transformers to a non-technical person?
--------------------------------------------------------------------------------
A: "Imagine you're reading a book and trying to understand a sentence.

   Traditional methods: Read word by word, remembering what came before.
   
   Transformers: Look at ALL words at once and figure out which words 
   are important for understanding each other word.
   
   It's like having a conversation where you can see the entire 
   dialogue at once, and you can instantly see which past statements 
   are relevant to the current topic.
   
   This 'attention' to relevant information is why transformers are 
   so good at understanding language."

================================================================================
"""

def print_qa():
    print(TRANSFORMER_INTERVIEW_QA)

if __name__ == "__main__":
    print("Transformers & Attention Interview Questions - 40 Q&A")
    print("Run print_qa() to see all questions")
