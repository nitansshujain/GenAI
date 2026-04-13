# 📊 ML Foundations - NumPy & Math

> Mathematics and NumPy for GenAI

---

## 📚 Contents

| File | Topics |
|------|--------|
| `01_arrays.py` | NumPy array basics |
| `02_operations.py` | Array operations |
| `03_linear_algebra.py` | Linear algebra |
| `interview_questions.py` | 25+ NumPy Q&A |

---

## 🔢 NumPy Essentials

### Array Creation
```python
import numpy as np

# Basic arrays
a = np.array([1, 2, 3])
b = np.zeros((3, 4))
c = np.ones((2, 3))
d = np.random.randn(3, 4)  # Normal distribution

# Useful functions
np.arange(0, 10, 2)     # [0, 2, 4, 6, 8]
np.linspace(0, 1, 5)    # [0, 0.25, 0.5, 0.75, 1]
np.eye(3)               # 3x3 identity matrix
```

### Array Properties
```python
arr = np.random.randn(3, 4, 5)

arr.shape      # (3, 4, 5)
arr.ndim       # 3
arr.size       # 60
arr.dtype      # float64
```

### Reshaping
```python
arr = np.arange(12)

arr.reshape(3, 4)      # 3x4 matrix
arr.reshape(3, -1)     # -1 = infer dimension
arr.flatten()          # Back to 1D
arr.T                  # Transpose
```

### Indexing & Slicing
```python
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

arr[0, 1]          # 2 (element)
arr[0, :]          # [1, 2, 3] (first row)
arr[:, 0]          # [1, 4, 7] (first column)
arr[1:, 1:]        # [[5, 6], [8, 9]] (subarray)
arr[arr > 5]       # [6, 7, 8, 9] (boolean indexing)
```

---

## 🧮 Key Operations for GenAI

### Broadcasting
```python
# Rules: Compare shapes from RIGHT, must be equal OR one is 1

a = np.array([[1, 2, 3]])    # Shape: (1, 3)
b = np.array([[1], [2]])     # Shape: (2, 1)
c = a + b                    # Shape: (2, 3)

# Example: Normalize embeddings
embeddings = np.random.randn(100, 768)
norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
normalized = embeddings / norms  # Broadcasts correctly
```

### Softmax
```python
def softmax(x, axis=-1):
    """Numerically stable softmax."""
    x_max = np.max(x, axis=axis, keepdims=True)
    exp_x = np.exp(x - x_max)
    return exp_x / np.sum(exp_x, axis=axis, keepdims=True)

# Test
logits = np.array([2.0, 1.0, 0.1])
probs = softmax(logits)  # [0.659, 0.242, 0.099]
```

### Cosine Similarity
```python
def cosine_similarity(a, b):
    """Similarity between two vectors."""
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Batch version
def batch_cosine_similarity(queries, documents):
    """All pairwise similarities."""
    q_norm = queries / np.linalg.norm(queries, axis=1, keepdims=True)
    d_norm = documents / np.linalg.norm(documents, axis=1, keepdims=True)
    return q_norm @ d_norm.T
```

### Matrix Multiplication
```python
# @ operator (recommended)
C = A @ B

# Equivalent
C = np.matmul(A, B)
C = np.dot(A, B)

# Batch matmul
# A: (batch, m, n), B: (batch, n, p) → C: (batch, m, p)
C = np.matmul(A, B)
```

---

## 📐 Linear Algebra for Attention

### Attention Formula
```
Attention(Q, K, V) = softmax(QK^T / √d_k) × V

Where:
- Q: Queries (seq_len, d_k)
- K: Keys (seq_len, d_k)
- V: Values (seq_len, d_v)
- d_k: Key dimension (for scaling)
```

### Implementation
```python
def attention(Q, K, V):
    d_k = Q.shape[-1]
    
    # QK^T
    scores = Q @ K.T
    
    # Scale by √d_k
    scores = scores / np.sqrt(d_k)
    
    # Softmax
    weights = softmax(scores)
    
    # Weighted sum of values
    output = weights @ V
    
    return output, weights
```

---

## ❓ Top Interview Questions

### Q1: What is broadcasting?
**Answer:** NumPy's ability to perform operations on arrays with different shapes. Rules: compare shapes from right, dimensions must be equal or one must be 1.

### Q2: Why subtract max in softmax?
**Answer:** Numerical stability. exp(large number) → infinity. By subtracting max, largest value becomes 0, exp(0) = 1.

### Q3: Implement softmax from scratch
```python
def softmax(x, axis=-1):
    x_max = np.max(x, axis=axis, keepdims=True)
    exp_x = np.exp(x - x_max)
    return exp_x / np.sum(exp_x, axis=axis, keepdims=True)
```

### Q4: What is cosine similarity range?
**Answer:** -1 to 1. For normalized embeddings (positive values), typically 0 to 1. 1 = identical, 0 = orthogonal.

### Q5: Why divide by √d_k in attention?
**Answer:** As d_k grows, dot products grow large, pushing softmax into regions with tiny gradients. Scaling keeps variance consistent.

### Q6: Difference between np.dot and @?
**Answer:** For 2D arrays, same. @ is preferred for readability. np.dot has different behavior for higher dimensions.

---

## ✅ Checklist

- [ ] Create and manipulate arrays
- [ ] Understand broadcasting rules
- [ ] Implement softmax correctly
- [ ] Calculate cosine similarity
- [ ] Perform matrix multiplication
- [ ] Understand attention math
