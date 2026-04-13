"""
================================================================================
NLP & TRANSFORMERS - Complete Guide
================================================================================

Covers:
1. Text Preprocessing
2. Text Representation (BoW, TF-IDF, Embeddings)
3. Tokenization (BPE, WordPiece, SentencePiece)
4. Attention Mechanism
5. Transformer Architecture
6. BERT vs GPT
"""

print("=" * 70)
print("NLP & TRANSFORMERS - Complete Guide")
print("=" * 70)

import re
from typing import List, Dict, Tuple
from dataclasses import dataclass
from collections import Counter
import math


# =============================================================================
# SECTION 1: TEXT PREPROCESSING
# =============================================================================

TEXT_PREPROCESSING = """
================================================================================
SECTION 1: TEXT PREPROCESSING
================================================================================

PIPELINE:
━━━━━━━━━
1. Lowercasing
2. Remove punctuation/special chars
3. Tokenization (split into words/tokens)
4. Remove stop words
5. Stemming OR Lemmatization
6. (Optional) Handle contractions, URLs, etc.

STEMMING vs LEMMATIZATION:
━━━━━━━━━━━━━━━━━━━━━━━━━━
Stemming: Rule-based, chops endings
  "running" → "run"
  "better" → "better" (wrong!)

Lemmatization: Dictionary-based, finds root form
  "running" → "run"
  "better" → "good" (correct!)
"""
print(TEXT_PREPROCESSING)

print(">>> Text Preprocessing Example")
print("-" * 40)


def preprocess_text(text: str, remove_stopwords: bool = True) -> List[str]:
    """Basic text preprocessing pipeline."""
    
    # Common English stop words
    STOP_WORDS = {
        'a', 'an', 'the', 'is', 'are', 'was', 'were', 'be', 'been',
        'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will',
        'would', 'could', 'should', 'may', 'might', 'must', 'shall',
        'can', 'of', 'at', 'by', 'for', 'with', 'about', 'to', 'from',
        'in', 'on', 'and', 'or', 'but', 'if', 'then', 'so', 'as',
        'it', 'its', 'this', 'that', 'these', 'those', 'i', 'you', 'he',
        'she', 'we', 'they', 'what', 'which', 'who', 'whom'
    }
    
    # 1. Lowercase
    text = text.lower()
    
    # 2. Remove punctuation and special characters
    text = re.sub(r'[^a-z0-9\s]', '', text)
    
    # 3. Tokenize (split on whitespace)
    tokens = text.split()
    
    # 4. Remove stop words
    if remove_stopwords:
        tokens = [t for t in tokens if t not in STOP_WORDS]
    
    return tokens


# Demo
sample_text = "The quick brown fox jumps over the lazy dog! It's a classic example."
tokens = preprocess_text(sample_text)
print(f"Original: {sample_text}")
print(f"Processed: {tokens}")


# =============================================================================
# SECTION 2: TEXT REPRESENTATION
# =============================================================================

TEXT_REPRESENTATION = """
================================================================================
SECTION 2: TEXT REPRESENTATION
================================================================================

METHODS (Evolution):
━━━━━━━━━━━━━━━━━━━━
1. ONE-HOT: Sparse, no semantics
2. BAG OF WORDS (BoW): Word counts
3. TF-IDF: Term frequency × Inverse document frequency
4. WORD2VEC/GLOVE: Dense embeddings, captures semantics
5. TRANSFORMER EMBEDDINGS: Contextual (BERT, GPT)

TF-IDF FORMULA:
━━━━━━━━━━━━━━━
TF(t,d) = count(t in d) / total_words(d)
IDF(t) = log(total_docs / docs_containing_t)
TF-IDF(t,d) = TF(t,d) × IDF(t)
"""
print(TEXT_REPRESENTATION)

print(">>> Text Representation Examples")
print("-" * 40)


class BagOfWords:
    """Simple Bag of Words implementation."""
    
    def __init__(self):
        self.vocabulary: Dict[str, int] = {}
    
    def fit(self, documents: List[List[str]]):
        """Build vocabulary from documents."""
        all_words = set()
        for doc in documents:
            all_words.update(doc)
        self.vocabulary = {word: idx for idx, word in enumerate(sorted(all_words))}
    
    def transform(self, document: List[str]) -> List[int]:
        """Convert document to BoW vector."""
        vector = [0] * len(self.vocabulary)
        word_counts = Counter(document)
        for word, count in word_counts.items():
            if word in self.vocabulary:
                vector[self.vocabulary[word]] = count
        return vector


class TFIDF:
    """Simple TF-IDF implementation."""
    
    def __init__(self):
        self.vocabulary: Dict[str, int] = {}
        self.idf: Dict[str, float] = {}
    
    def fit(self, documents: List[List[str]]):
        """Compute IDF values."""
        all_words = set()
        for doc in documents:
            all_words.update(doc)
        self.vocabulary = {word: idx for idx, word in enumerate(sorted(all_words))}
        
        # Compute IDF
        n_docs = len(documents)
        doc_freq = Counter()
        for doc in documents:
            unique_words = set(doc)
            doc_freq.update(unique_words)
        
        for word in self.vocabulary:
            self.idf[word] = math.log(n_docs / (doc_freq[word] + 1)) + 1
    
    def transform(self, document: List[str]) -> List[float]:
        """Convert document to TF-IDF vector."""
        vector = [0.0] * len(self.vocabulary)
        word_counts = Counter(document)
        total_words = len(document)
        
        for word, count in word_counts.items():
            if word in self.vocabulary:
                tf = count / total_words
                idf = self.idf.get(word, 1.0)
                vector[self.vocabulary[word]] = tf * idf
        
        return vector


# Demo
docs = [
    ["machine", "learning", "is", "great"],
    ["deep", "learning", "is", "subset", "of", "machine", "learning"],
    ["nlp", "uses", "machine", "learning"]
]

bow = BagOfWords()
bow.fit(docs)
print(f"Vocabulary: {list(bow.vocabulary.keys())[:5]}...")
print(f"BoW vector: {bow.transform(docs[0])[:5]}...")

tfidf = TFIDF()
tfidf.fit(docs)
print(f"TF-IDF vector: {[f'{x:.2f}' for x in tfidf.transform(docs[0])[:5]]}...")


# =============================================================================
# SECTION 3: TOKENIZATION
# =============================================================================

TOKENIZATION = """
================================================================================
SECTION 3: MODERN TOKENIZATION
================================================================================

SUBWORD TOKENIZATION:
━━━━━━━━━━━━━━━━━━━━━
Problem: Fixed vocabulary can't handle all words.
Solution: Break words into subword units.

METHODS:
━━━━━━━━
1. BPE (Byte Pair Encoding) - GPT
   "lowest" → ["low", "est"]
   Iteratively merge most frequent pairs

2. WordPiece - BERT
   "playing" → ["play", "##ing"]
   Uses ## prefix for continuations

3. SentencePiece - T5, LLaMA
   Language-agnostic, treats text as raw bytes
   
4. tiktoken - OpenAI
   BPE optimized for GPT models
"""
print(TOKENIZATION)

print(">>> Tokenization Example")
print("-" * 40)


class SimpleBPE:
    """Simplified BPE tokenizer for demonstration."""
    
    def __init__(self, vocab_size: int = 100):
        self.vocab_size = vocab_size
        self.merges: List[Tuple[str, str]] = []
        self.vocab: Dict[str, int] = {}
    
    def _get_pairs(self, tokens: List[str]) -> Counter:
        """Get all adjacent pairs and their counts."""
        pairs = Counter()
        for i in range(len(tokens) - 1):
            pairs[(tokens[i], tokens[i + 1])] += 1
        return pairs
    
    def train(self, text: str):
        """Train BPE on text (simplified)."""
        # Start with character-level tokens
        tokens = list(text.replace(" ", "_"))
        
        # Add base characters to vocab
        self.vocab = {c: i for i, c in enumerate(set(tokens))}
        
        # Iteratively merge most common pairs
        while len(self.vocab) < self.vocab_size:
            pairs = self._get_pairs(tokens)
            if not pairs:
                break
            
            best_pair = pairs.most_common(1)[0][0]
            new_token = best_pair[0] + best_pair[1]
            
            self.merges.append(best_pair)
            self.vocab[new_token] = len(self.vocab)
            
            # Apply merge
            new_tokens = []
            i = 0
            while i < len(tokens):
                if i < len(tokens) - 1 and (tokens[i], tokens[i + 1]) == best_pair:
                    new_tokens.append(new_token)
                    i += 2
                else:
                    new_tokens.append(tokens[i])
                    i += 1
            tokens = new_tokens
    
    def tokenize(self, text: str) -> List[str]:
        """Tokenize text using learned merges."""
        tokens = list(text.replace(" ", "_"))
        
        for pair in self.merges:
            new_token = pair[0] + pair[1]
            new_tokens = []
            i = 0
            while i < len(tokens):
                if i < len(tokens) - 1 and (tokens[i], tokens[i + 1]) == pair:
                    new_tokens.append(new_token)
                    i += 2
                else:
                    new_tokens.append(tokens[i])
                    i += 1
            tokens = new_tokens
        
        return tokens


# Demo BPE
bpe = SimpleBPE(vocab_size=30)
bpe.train("low lower lowest")
print(f"Merges learned: {bpe.merges[:5]}")
print(f"Tokenization: {bpe.tokenize('lowest')}")


# Using tiktoken (OpenAI's tokenizer)
print("\n>>> tiktoken Example (conceptual)")
print("-" * 40)
print("""
import tiktoken

enc = tiktoken.encoding_for_model("gpt-4")

text = "Hello, world!"
tokens = enc.encode(text)  # [9906, 11, 1917, 0]
decoded = enc.decode(tokens)  # "Hello, world!"

# Token count
num_tokens = len(tokens)  # 4
""")


# =============================================================================
# SECTION 4: ATTENTION MECHANISM
# =============================================================================

ATTENTION = """
================================================================================
SECTION 4: ATTENTION MECHANISM
================================================================================

INTUITION:
━━━━━━━━━━
"Pay attention to relevant parts of input"

Instead of compressing all input into fixed vector,
attention allows model to look at ALL input positions
and weight their importance.

SCALED DOT-PRODUCT ATTENTION:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Attention(Q, K, V) = softmax(QK^T / √d_k) × V

Q (Query): What am I looking for?
K (Key): What do I contain?
V (Value): What do I return if matched?

d_k = dimension of keys (for scaling)

SELF-ATTENTION:
━━━━━━━━━━━━━━━
Q, K, V all come from same input sequence.
Each position attends to all positions.
"""
print(ATTENTION)

print(">>> Attention Implementation")
print("-" * 40)


def softmax(x: List[float]) -> List[float]:
    """Compute softmax."""
    max_x = max(x)
    exp_x = [math.exp(xi - max_x) for xi in x]
    sum_exp = sum(exp_x)
    return [e / sum_exp for e in exp_x]


def dot_product(a: List[float], b: List[float]) -> float:
    """Compute dot product."""
    return sum(ai * bi for ai, bi in zip(a, b))


def scaled_dot_product_attention(
    query: List[List[float]],
    key: List[List[float]],
    value: List[List[float]]
) -> List[List[float]]:
    """
    Simplified scaled dot-product attention.
    
    query, key, value: [seq_len, d_model]
    """
    seq_len = len(query)
    d_k = len(query[0])
    scale = math.sqrt(d_k)
    
    # Compute attention scores: QK^T / sqrt(d_k)
    scores = []
    for i in range(seq_len):
        row = []
        for j in range(seq_len):
            score = dot_product(query[i], key[j]) / scale
            row.append(score)
        scores.append(row)
    
    # Apply softmax to each row
    attention_weights = [softmax(row) for row in scores]
    
    # Multiply by values
    output = []
    d_v = len(value[0])
    for i in range(seq_len):
        out_row = [0.0] * d_v
        for j in range(seq_len):
            for k in range(d_v):
                out_row[k] += attention_weights[i][j] * value[j][k]
        output.append(out_row)
    
    return output


# Demo attention
print("Scaled Dot-Product Attention:")
query = [[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]]
key = [[1.0, 0.0], [0.0, 1.0], [0.5, 0.5]]
value = [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]]

output = scaled_dot_product_attention(query, key, value)
print(f"  Q shape: {len(query)}x{len(query[0])}")
print(f"  Output shape: {len(output)}x{len(output[0])}")
print(f"  First output: {[f'{x:.2f}' for x in output[0]]}")


# =============================================================================
# SECTION 5: TRANSFORMER ARCHITECTURE
# =============================================================================

TRANSFORMER = """
================================================================================
SECTION 5: TRANSFORMER ARCHITECTURE
================================================================================

COMPONENTS:
━━━━━━━━━━━
1. Input Embedding + Positional Encoding
2. Multi-Head Self-Attention
3. Add & Norm (Residual + LayerNorm)
4. Feed-Forward Network (FFN)
5. Add & Norm

MULTI-HEAD ATTENTION:
━━━━━━━━━━━━━━━━━━━━━
- Multiple attention heads in parallel
- Each head learns different patterns
- Concatenate outputs, project back

MultiHead(Q, K, V) = Concat(head_1, ..., head_h) × W_O
where head_i = Attention(Q×W_Qi, K×W_Ki, V×W_Vi)

FEED-FORWARD NETWORK:
━━━━━━━━━━━━━━━━━━━━━
FFN(x) = ReLU(x × W_1 + b_1) × W_2 + b_2

Usually d_ff = 4 × d_model

POSITIONAL ENCODING:
━━━━━━━━━━━━━━━━━━━━
Transformers have no inherent position sense.
Add position information to embeddings.

PE(pos, 2i) = sin(pos / 10000^(2i/d))
PE(pos, 2i+1) = cos(pos / 10000^(2i/d))
"""
print(TRANSFORMER)

print(">>> Transformer Components")
print("-" * 40)


def positional_encoding(seq_len: int, d_model: int) -> List[List[float]]:
    """Generate sinusoidal positional encoding."""
    pe = []
    for pos in range(seq_len):
        row = []
        for i in range(d_model):
            if i % 2 == 0:
                val = math.sin(pos / (10000 ** (i / d_model)))
            else:
                val = math.cos(pos / (10000 ** ((i - 1) / d_model)))
            row.append(val)
        pe.append(row)
    return pe


# Demo positional encoding
pe = positional_encoding(seq_len=4, d_model=8)
print("Positional Encoding (4 positions, 8 dims):")
for i, row in enumerate(pe):
    print(f"  Position {i}: {[f'{x:.2f}' for x in row[:4]]}...")


# =============================================================================
# SECTION 6: BERT vs GPT
# =============================================================================

BERT_VS_GPT = """
================================================================================
SECTION 6: BERT vs GPT
================================================================================

┌──────────────────┬─────────────────────┬─────────────────────┐
│ Aspect           │ BERT                │ GPT                 │
├──────────────────┼─────────────────────┼─────────────────────┤
│ Type             │ Encoder-only        │ Decoder-only        │
│ Attention        │ Bidirectional       │ Causal (left-only)  │
│ Training         │ Masked LM + NSP     │ Next token predict  │
│ Use Case         │ Understanding       │ Generation          │
│ Examples         │ Classification,     │ Text generation,    │
│                  │ NER, QA             │ Completion, Chat    │
│ Architecture     │ Transformer encoder │ Transformer decoder │
│ Context          │ Sees full context   │ Only sees past      │
└──────────────────┴─────────────────────┴─────────────────────┘

BERT (Bidirectional Encoder):
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
- Masked Language Model: Predict [MASK] tokens
- Bidirectional: Can see both left and right context
- Good for: Classification, NER, QA, similarity

GPT (Generative Pre-trained Transformer):
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
- Autoregressive: Predicts next token
- Causal attention: Only sees previous tokens
- Good for: Text generation, completion, chat
"""
print(BERT_VS_GPT)


# =============================================================================
# QUICK REFERENCE
# =============================================================================

QUICK_REFERENCE = """
================================================================================
QUICK REFERENCE
================================================================================

PREPROCESSING PIPELINE:
  lowercase → remove_punct → tokenize → remove_stopwords → stem/lemmatize

TEXT REPRESENTATION EVOLUTION:
  One-Hot → BoW → TF-IDF → Word2Vec → Transformers

TOKENIZATION:
  BPE (GPT) | WordPiece (BERT) | SentencePiece (T5)

ATTENTION FORMULA:
  Attention(Q, K, V) = softmax(QK^T / √d_k) × V

TRANSFORMER LAYER:
  Input → MultiHeadAttn → Add&Norm → FFN → Add&Norm → Output

BERT vs GPT:
  BERT = Encoder, bidirectional, understanding
  GPT = Decoder, causal, generation
"""
print(QUICK_REFERENCE)


# =============================================================================
# SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("✅ NLP & TRANSFORMERS COMPLETE!")
print("=" * 70)
print("""
COVERED:
✓ Text Preprocessing (cleaning, tokenization, stemming/lemmatization)
✓ Text Representation (BoW, TF-IDF, embeddings)
✓ Modern Tokenization (BPE, WordPiece, SentencePiece, tiktoken)
✓ Attention Mechanism (scaled dot-product, self-attention)
✓ Transformer Architecture (multi-head, FFN, positional encoding)
✓ BERT vs GPT comparison
""")
