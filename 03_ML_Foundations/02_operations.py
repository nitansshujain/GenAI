"""
NumPy Operations
=================

Array operations are the core of neural network computations.
Every layer in a neural network is essentially: output = activation(weights @ input + bias)
"""

import numpy as np

# =============================================================================
# ARITHMETIC OPERATIONS
# =============================================================================

print("=" * 60)
print("ARITHMETIC OPERATIONS (Element-wise)")
print("=" * 60)

a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])

print(f"a = {a}")
print(f"b = {b}")

# Element-wise operations (NO LOOPS needed!)
print(f"\na + b = {a + b}")
print(f"a - b = {a - b}")
print(f"a * b = {a * b}")  # Element-wise, NOT matrix multiplication!
print(f"a / b = {a / b}")
print(f"a ** 2 = {a ** 2}")  # Square each element

# Operations with scalar
print(f"\na * 2 = {a * 2}")
print(f"a + 10 = {a + 10}")

# Mathematical functions
print(f"\nnp.sqrt(a) = {np.sqrt(a)}")
print(f"np.exp(a) = {np.exp(a)}")  # e^x - used in softmax!
print(f"np.log(a) = {np.log(a)}")  # Natural log - used in loss functions!


# =============================================================================
# BROADCASTING - AUTOMATIC DIMENSION EXPANSION
# =============================================================================

print("\n" + "=" * 60)
print("BROADCASTING - Most Important Concept!")
print("=" * 60)

"""
Broadcasting allows operations between arrays of different shapes.
NumPy automatically expands the smaller array to match the larger one.

Rules:
1. Compare shapes from right to left
2. Dimensions are compatible if they're equal OR one of them is 1
3. Arrays with fewer dimensions are padded with 1s on the left
"""

# Example 1: Add vector to matrix (add bias to all samples)
matrix = np.array([[1, 2, 3],
                   [4, 5, 6],
                   [7, 8, 9]])
vector = np.array([10, 20, 30])

print(f"Matrix (3, 3):\n{matrix}")
print(f"Vector (3,): {vector}")
print(f"\nMatrix + Vector (broadcasts to each row):\n{matrix + vector}")

# Example 2: Column vector broadcasting
col_vector = np.array([[100], [200], [300]])  # Shape (3, 1)
print(f"\nColumn vector (3, 1):\n{col_vector}")
print(f"Matrix + Column vector (broadcasts to each column):\n{matrix + col_vector}")

# Example 3: Outer product style (both broadcast)
row = np.array([1, 2, 3])      # Shape (3,)
col = np.array([[10], [20]])   # Shape (2, 1)
print(f"\nRow (3,): {row}")
print(f"Col (2, 1):\n{col}")
print(f"Row + Col (outer addition):\n{row + col}")  # Shape (2, 3)

"""
ML Context:
- Adding bias: output = W @ x + b (b broadcasts across batch)
- Normalizing: (x - mean) / std (mean/std broadcast)
- Attention scores: Adding mask to attention matrix
"""


# =============================================================================
# MATRIX OPERATIONS - Core of Neural Networks
# =============================================================================

print("\n" + "=" * 60)
print("MATRIX MULTIPLICATION - Heart of Neural Networks")
print("=" * 60)

# Matrix multiplication: (m, n) @ (n, p) → (m, p)
A = np.array([[1, 2],
              [3, 4],
              [5, 6]])  # Shape (3, 2)

B = np.array([[7, 8, 9],
              [10, 11, 12]])  # Shape (2, 3)

print(f"A (3, 2):\n{A}")
print(f"B (2, 3):\n{B}")

# Matrix multiplication (3 equivalent ways)
result = np.matmul(A, B)
print(f"\nnp.matmul(A, B) - Shape {result.shape}:\n{result}")

result2 = A @ B  # Preferred syntax (Python 3.5+)
print(f"\nA @ B:\n{result2}")

result3 = np.dot(A, B)  # Also works, but @ is clearer
print(f"\nnp.dot(A, B):\n{result3}")

# Neural Network Forward Pass Example
print("\n--- Neural Network Forward Pass ---")
# Input: 2 samples, 3 features each
X = np.array([[0.1, 0.2, 0.3],
              [0.4, 0.5, 0.6]])  # Shape (2, 3)

# Weights: Transform 3 features to 4 outputs
W = np.random.randn(3, 4)  # Shape (3, 4)

# Bias: One per output
b = np.zeros(4)  # Shape (4,)

# Forward pass: output = X @ W + b
output = X @ W + b
print(f"Input shape: {X.shape}")
print(f"Weights shape: {W.shape}")
print(f"Output shape: {output.shape}")


# =============================================================================
# DOT PRODUCT - Measures Similarity
# =============================================================================

print("\n" + "=" * 60)
print("DOT PRODUCT - Similarity Measure")
print("=" * 60)

# For 1D vectors, dot product measures similarity
vec1 = np.array([1, 2, 3])
vec2 = np.array([4, 5, 6])

dot_product = np.dot(vec1, vec2)
print(f"vec1: {vec1}")
print(f"vec2: {vec2}")
print(f"Dot product: {dot_product}")  # 1*4 + 2*5 + 3*6 = 32

# Cosine similarity (used in embeddings)
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Similar vectors have high cosine similarity
similar_vec = np.array([2, 4, 6])
different_vec = np.array([-1, -2, -3])

print(f"\nCosine similarity (vec1, similar): {cosine_similarity(vec1, similar_vec):.4f}")
print(f"Cosine similarity (vec1, different): {cosine_similarity(vec1, different_vec):.4f}")

"""
ML Context:
- Embedding similarity: Find similar words/sentences
- Attention mechanism: Query @ Key^T gives similarity scores
- Recommendation: User embedding @ Item embedding
"""


# =============================================================================
# AGGREGATION FUNCTIONS
# =============================================================================

print("\n" + "=" * 60)
print("AGGREGATION FUNCTIONS")
print("=" * 60)

arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])
print(f"Array:\n{arr}")

# Global aggregations
print(f"\nGlobal:")
print(f"Sum: {np.sum(arr)}")
print(f"Mean: {np.mean(arr)}")
print(f"Std: {np.std(arr):.4f}")
print(f"Min: {np.min(arr)}, Max: {np.max(arr)}")

# Axis-based aggregations (VERY important in ML!)
# axis=0: operate along rows (collapse rows, keep columns)
# axis=1: operate along columns (collapse columns, keep rows)
print(f"\nAlong axis=0 (per column):")
print(f"Sum: {np.sum(arr, axis=0)}")
print(f"Mean: {np.mean(arr, axis=0)}")

print(f"\nAlong axis=1 (per row):")
print(f"Sum: {np.sum(arr, axis=1)}")
print(f"Mean: {np.mean(arr, axis=1)}")

# Keep dimensions (useful for broadcasting)
mean_keepdims = np.mean(arr, axis=1, keepdims=True)
print(f"\nMean with keepdims (shape {mean_keepdims.shape}):\n{mean_keepdims}")


# =============================================================================
# ARGMAX/ARGMIN - Finding Positions
# =============================================================================

print("\n" + "=" * 60)
print("ARGMAX/ARGMIN - Finding Indices")
print("=" * 60)

# Model predictions (3 samples, 4 classes)
predictions = np.array([[0.1, 0.7, 0.1, 0.1],
                        [0.3, 0.2, 0.4, 0.1],
                        [0.1, 0.1, 0.1, 0.7]])
print(f"Predictions:\n{predictions}")

# Get predicted class (highest probability)
predicted_classes = np.argmax(predictions, axis=1)
print(f"\nPredicted classes: {predicted_classes}")

# Get confidence (max probability)
confidences = np.max(predictions, axis=1)
print(f"Confidences: {confidences}")


# =============================================================================
# COMPARISON OPERATIONS
# =============================================================================

print("\n" + "=" * 60)
print("COMPARISON OPERATIONS")
print("=" * 60)

arr = np.array([1, 5, 3, 8, 2, 9, 4])
print(f"Array: {arr}")

# Element-wise comparison (returns boolean array)
print(f"\narr > 4: {arr > 4}")
print(f"arr == 5: {arr == 5}")

# Count matching elements
print(f"Count > 4: {np.sum(arr > 4)}")

# Filter elements
print(f"Elements > 4: {arr[arr > 4]}")

# Where function (conditional selection)
result = np.where(arr > 4, arr, 0)  # if > 4, keep; else 0
print(f"np.where(arr > 4, arr, 0): {result}")


# =============================================================================
# PRACTICAL: IMPLEMENT SOFTMAX
# =============================================================================

print("\n" + "=" * 60)
print("PRACTICAL: Implement Softmax")
print("=" * 60)

def softmax(x, axis=-1):
    """
    Softmax converts logits to probabilities.
    Used in classification and attention mechanisms.
    
    Formula: softmax(x_i) = e^(x_i) / sum(e^(x_j))
    """
    # Subtract max for numerical stability (prevents overflow)
    x_max = np.max(x, axis=axis, keepdims=True)
    exp_x = np.exp(x - x_max)
    sum_exp = np.sum(exp_x, axis=axis, keepdims=True)
    return exp_x / sum_exp


# Test softmax
logits = np.array([[2.0, 1.0, 0.1],
                   [1.0, 2.0, 3.0]])
probs = softmax(logits)

print(f"Logits:\n{logits}")
print(f"\nSoftmax probabilities:\n{probs}")
print(f"Sum per row (should be 1): {np.sum(probs, axis=1)}")


# =============================================================================
# PRACTICAL: NORMALIZE DATA
# =============================================================================

print("\n" + "=" * 60)
print("PRACTICAL: Data Normalization")
print("=" * 60)

# Simulated features (3 samples, 4 features)
data = np.array([[100, 0.5, 20, 1000],
                 [150, 0.8, 30, 1500],
                 [120, 0.6, 25, 1200]])

print(f"Original data:\n{data}")

# Min-Max normalization (scale to [0, 1])
min_vals = np.min(data, axis=0)
max_vals = np.max(data, axis=0)
normalized = (data - min_vals) / (max_vals - min_vals)
print(f"\nMin-Max normalized:\n{normalized}")

# Z-score normalization (mean=0, std=1)
mean = np.mean(data, axis=0)
std = np.std(data, axis=0)
standardized = (data - mean) / std
print(f"\nZ-score standardized:\n{standardized}")
print(f"Mean after standardization: {np.mean(standardized, axis=0)}")
print(f"Std after standardization: {np.std(standardized, axis=0)}")


# =============================================================================
# INTERVIEW QUESTIONS
# =============================================================================

print("\n" + "=" * 60)
print("INTERVIEW QUESTIONS")
print("=" * 60)

print("""
Q1: What's the difference between * and @ in NumPy?
A: * is element-wise multiplication (Hadamard product)
   @ is matrix multiplication (dot product for 2D arrays)
   
   a = np.array([[1, 2], [3, 4]])
   b = np.array([[5, 6], [7, 8]])
   a * b  # [[5, 12], [21, 32]] - element-wise
   a @ b  # [[19, 22], [43, 50]] - matrix multiplication

Q2: Why subtract max before computing softmax?
A: For numerical stability. e^x can overflow for large x.
   Since softmax(x) = softmax(x - c) for any constant c,
   subtracting max(x) keeps values in a safe range.

Q3: Explain axis=0 vs axis=1 in aggregation functions.
A: axis=0: Operate down rows (reduce rows, keep columns)
   axis=1: Operate across columns (reduce columns, keep rows)
   
   Think of it as "collapsing" that axis:
   - axis=0: Collapse all rows into one → result has shape (..., cols)
   - axis=1: Collapse all cols into one → result has shape (rows, ...)

Q4: How does broadcasting work?
A: NumPy automatically expands arrays to compatible shapes.
   Rules (compare from right):
   1. Dimensions must be equal, OR
   2. One of them must be 1
   3. Missing dimensions treated as 1
   
   (3, 4) + (4,) → (3, 4) + (1, 4) → works!
   (3, 4) + (3,) → (3, 4) + (1, 3) → ERROR! (4 != 3)
""")
