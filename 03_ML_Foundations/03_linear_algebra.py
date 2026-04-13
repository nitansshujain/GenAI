"""
Linear Algebra with NumPy
==========================

Linear algebra is the mathematical foundation of deep learning.
Neural networks are essentially a series of matrix transformations.
"""

import numpy as np

# =============================================================================
# VECTORS
# =============================================================================

print("=" * 60)
print("VECTORS")
print("=" * 60)

"""
Vector: A 1D array of numbers representing a point or direction.

In ML, vectors represent:
- Word embeddings (semantic meaning of words)
- Feature vectors (data point properties)
- Gradients (direction of steepest ascent)
"""

# Creating vectors
v1 = np.array([1, 2, 3])
v2 = np.array([4, 5, 6])

print(f"v1 = {v1}")
print(f"v2 = {v2}")

# Vector norm (length/magnitude)
# L2 norm: sqrt(sum of squares)
norm_v1 = np.linalg.norm(v1)
print(f"\n||v1|| (L2 norm) = {norm_v1:.4f}")

# L1 norm: sum of absolute values
l1_norm = np.linalg.norm(v1, ord=1)
print(f"||v1|| (L1 norm) = {l1_norm}")

# Unit vector (normalized to length 1)
unit_v1 = v1 / np.linalg.norm(v1)
print(f"\nUnit vector of v1 = {unit_v1}")
print(f"Length of unit vector = {np.linalg.norm(unit_v1):.4f}")  # Should be 1

# Dot product (inner product)
dot = np.dot(v1, v2)
print(f"\nv1 · v2 = {dot}")  # 1*4 + 2*5 + 3*6 = 32


# =============================================================================
# COSINE SIMILARITY - Critical for Embeddings!
# =============================================================================

print("\n" + "=" * 60)
print("COSINE SIMILARITY - Used in Embeddings")
print("=" * 60)

"""
Cosine similarity measures the angle between two vectors.
- 1: Same direction (very similar)
- 0: Perpendicular (unrelated)
- -1: Opposite direction (very different)

Used in:
- Finding similar words/sentences
- Recommendation systems
- Semantic search (RAG)
"""

def cosine_similarity(a, b):
    """Calculate cosine similarity between two vectors."""
    dot_product = np.dot(a, b)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    return dot_product / (norm_a * norm_b)


# Simulate word embeddings (simplified)
king = np.array([0.5, 0.8, 0.1, 0.3])
queen = np.array([0.4, 0.9, 0.2, 0.35])
man = np.array([0.6, 0.3, 0.1, 0.5])
woman = np.array([0.4, 0.4, 0.2, 0.45])

print(f"Similarity(king, queen) = {cosine_similarity(king, queen):.4f}")
print(f"Similarity(king, man) = {cosine_similarity(king, man):.4f}")
print(f"Similarity(man, woman) = {cosine_similarity(man, woman):.4f}")

# Famous: king - man + woman ≈ queen
result = king - man + woman
print(f"\nking - man + woman:")
print(f"Similarity with queen: {cosine_similarity(result, queen):.4f}")


# =============================================================================
# MATRICES
# =============================================================================

print("\n" + "=" * 60)
print("MATRICES")
print("=" * 60)

"""
Matrix: A 2D array of numbers.

In ML, matrices represent:
- Weights (transformations between layers)
- Data batches (rows=samples, cols=features)
- Images (rows × columns of pixels)
"""

A = np.array([[1, 2, 3],
              [4, 5, 6]])
print(f"Matrix A (2×3):\n{A}")

# Transpose (swap rows and columns)
A_T = A.T
print(f"\nA transposed (3×2):\n{A_T}")

# Matrix properties
print(f"\nShape: {A.shape}")
print(f"Rank: {np.linalg.matrix_rank(A)}")

# Square matrix properties
B = np.array([[4, 7],
              [2, 6]])
print(f"\nSquare matrix B:\n{B}")

# Determinant (measures how matrix scales space)
det_B = np.linalg.det(B)
print(f"Determinant: {det_B}")

# Trace (sum of diagonal elements)
trace_B = np.trace(B)
print(f"Trace: {trace_B}")


# =============================================================================
# MATRIX MULTIPLICATION - The Core Operation
# =============================================================================

print("\n" + "=" * 60)
print("MATRIX MULTIPLICATION")
print("=" * 60)

"""
Matrix multiplication: (m×n) @ (n×p) → (m×p)
The inner dimensions must match!

In a neural network layer:
- Input: (batch_size, in_features)
- Weights: (in_features, out_features)
- Output: (batch_size, out_features)
"""

# Input data: 3 samples, 4 features each
X = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 10, 11, 12]])  # (3, 4)

# Weights: Transform 4 features to 2 outputs
W = np.array([[0.1, 0.5],
              [0.2, 0.6],
              [0.3, 0.7],
              [0.4, 0.8]])  # (4, 2)

# Forward pass
output = X @ W
print(f"Input shape: {X.shape}")
print(f"Weights shape: {W.shape}")
print(f"Output shape: {output.shape}")
print(f"\nOutput:\n{output}")


# =============================================================================
# MATRIX INVERSE
# =============================================================================

print("\n" + "=" * 60)
print("MATRIX INVERSE")
print("=" * 60)

"""
Matrix inverse: A @ A^(-1) = I (identity matrix)
Not all matrices have an inverse (must be square and non-singular).

Used in:
- Solving linear equations
- Linear regression (closed-form solution)
"""

A = np.array([[4, 7],
              [2, 6]])

A_inv = np.linalg.inv(A)
print(f"A:\n{A}")
print(f"\nA inverse:\n{A_inv}")

# Verify: A @ A^(-1) = Identity
identity = A @ A_inv
print(f"\nA @ A^(-1) (should be identity):\n{np.round(identity, 10)}")


# =============================================================================
# EIGENVALUES AND EIGENVECTORS
# =============================================================================

print("\n" + "=" * 60)
print("EIGENVALUES AND EIGENVECTORS")
print("=" * 60)

"""
For matrix A and vector v:
A @ v = λ * v

Where:
- v is an eigenvector (direction that doesn't change under transformation)
- λ is the eigenvalue (how much it scales)

Used in:
- PCA (dimensionality reduction)
- Understanding covariance matrices
- Stability analysis
"""

A = np.array([[4, -2],
              [1, 1]])

eigenvalues, eigenvectors = np.linalg.eig(A)

print(f"Matrix A:\n{A}")
print(f"\nEigenvalues: {eigenvalues}")
print(f"\nEigenvectors (columns):\n{eigenvectors}")

# Verify: A @ v = λ * v
v = eigenvectors[:, 0]  # First eigenvector
lambda_ = eigenvalues[0]
print(f"\nVerify A @ v = λ * v:")
print(f"A @ v = {A @ v}")
print(f"λ * v = {lambda_ * v}")


# =============================================================================
# PRACTICAL: PCA (Principal Component Analysis)
# =============================================================================

print("\n" + "=" * 60)
print("PRACTICAL: Simple PCA")
print("=" * 60)

"""
PCA finds the directions of maximum variance in data.
Used for dimensionality reduction.
"""

# Generate 2D data with correlation
np.random.seed(42)
mean = [0, 0]
cov = [[1, 0.8], [0.8, 1]]  # Correlated
data = np.random.multivariate_normal(mean, cov, 100)

print(f"Data shape: {data.shape}")

# Step 1: Center the data
data_centered = data - np.mean(data, axis=0)

# Step 2: Compute covariance matrix
cov_matrix = np.cov(data_centered.T)
print(f"\nCovariance matrix:\n{cov_matrix}")

# Step 3: Find eigenvectors (principal components)
eigenvalues, eigenvectors = np.linalg.eig(cov_matrix)

# Sort by eigenvalue (highest variance first)
idx = np.argsort(eigenvalues)[::-1]
eigenvalues = eigenvalues[idx]
eigenvectors = eigenvectors[:, idx]

print(f"\nEigenvalues (variance explained): {eigenvalues}")
print(f"Principal components:\n{eigenvectors}")

# Step 4: Project data onto first principal component
data_1d = data_centered @ eigenvectors[:, 0:1]
print(f"\nProjected data shape: {data_1d.shape}")


# =============================================================================
# SOLVING LINEAR EQUATIONS
# =============================================================================

print("\n" + "=" * 60)
print("SOLVING LINEAR EQUATIONS")
print("=" * 60)

"""
Solve: A @ x = b
Used in linear regression: (X^T @ X) @ w = X^T @ y
"""

# System: 2x + y = 5
#         x + 3y = 7

A = np.array([[2, 1],
              [1, 3]])
b = np.array([5, 7])

x = np.linalg.solve(A, b)
print(f"System: A @ x = b")
print(f"A:\n{A}")
print(f"b: {b}")
print(f"\nSolution x: {x}")
print(f"Verify A @ x: {A @ x}")


# =============================================================================
# PRACTICAL: LINEAR REGRESSION CLOSED FORM
# =============================================================================

print("\n" + "=" * 60)
print("PRACTICAL: Linear Regression (Closed Form)")
print("=" * 60)

"""
Linear regression: y = X @ w + b
Closed-form solution: w = (X^T @ X)^(-1) @ X^T @ y
"""

# Generate data
np.random.seed(42)
X = np.random.rand(100, 1) * 10  # 100 samples, 1 feature
true_w = 2.5
true_b = 3.0
y = X * true_w + true_b + np.random.randn(100, 1) * 0.5  # Add noise

# Add bias column (column of 1s)
X_with_bias = np.hstack([np.ones((100, 1)), X])

# Closed-form solution
# w = (X^T @ X)^(-1) @ X^T @ y
XtX = X_with_bias.T @ X_with_bias
XtX_inv = np.linalg.inv(XtX)
Xty = X_with_bias.T @ y
w = XtX_inv @ Xty

print(f"True weights: b={true_b}, w={true_w}")
print(f"Learned weights: b={w[0, 0]:.4f}, w={w[1, 0]:.4f}")


# =============================================================================
# INTERVIEW QUESTIONS
# =============================================================================

print("\n" + "=" * 60)
print("INTERVIEW QUESTIONS")
print("=" * 60)

print("""
Q1: What is the dot product and when is it used?
A: Dot product of vectors a and b = sum(a_i * b_i)
   Measures similarity/alignment between vectors.
   Used in: attention mechanism, embedding similarity, neural networks.

Q2: Explain the difference between element-wise and matrix multiplication.
A: Element-wise (*): Same shape arrays, multiply corresponding elements.
   Matrix multiplication (@): (m,n) @ (n,p) → (m,p), follows math rules.
   Neural networks use matrix multiplication for transformations.

Q3: What is cosine similarity and why is it used for embeddings?
A: Cosine similarity = dot(a,b) / (||a|| * ||b||)
   Measures angle between vectors (ignores magnitude).
   Range: [-1, 1] where 1 = identical direction.
   Used because embeddings vary in magnitude but similarity 
   depends on direction in semantic space.

Q4: Why is matrix multiplication the core operation in neural networks?
A: Each layer performs: output = activation(W @ input + b)
   This is a linear transformation that:
   - Maps features from one dimension to another
   - Learns relationships between inputs
   - Can be parallelized on GPUs efficiently

Q5: What are eigenvalues/eigenvectors used for in ML?
A: - PCA: Eigenvectors of covariance matrix are principal components
   - Understanding transformations (scaling, rotation)
   - Analyzing neural network dynamics
   - Spectral clustering
""")
