"""
NumPy Arrays - The Foundation of ML
=====================================

NumPy (Numerical Python) is THE foundation of all ML/AI in Python.
Every ML framework (PyTorch, TensorFlow) is built on NumPy concepts.

WHY NumPy?
- 50x faster than Python lists for numerical operations
- Memory efficient (contiguous storage)
- Supports vectorized operations (no loops needed)
- Foundation for PyTorch tensors

Install: pip install numpy
"""

import numpy as np

# =============================================================================
# CREATING ARRAYS
# =============================================================================

print("=" * 60)
print("CREATING ARRAYS")
print("=" * 60)

# From Python list
arr1 = np.array([1, 2, 3, 4, 5])
print(f"From list: {arr1}")
print(f"Type: {type(arr1)}")
print(f"Data type: {arr1.dtype}")

# 2D array (matrix) - like a spreadsheet or image
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
print(f"\n2D array:\n{matrix}")

# 3D array - like a batch of images or video
tensor_3d = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])
print(f"\n3D array shape: {tensor_3d.shape}")


# =============================================================================
# ARRAY CREATION FUNCTIONS
# =============================================================================

print("\n" + "=" * 60)
print("ARRAY CREATION FUNCTIONS")
print("=" * 60)

# Zeros - initialize weights
zeros = np.zeros((3, 4))
print(f"Zeros (3x4):\n{zeros}")

# Ones - useful for masks
ones = np.ones((2, 3))
print(f"\nOnes (2x3):\n{ones}")

# Identity matrix - used in linear algebra
identity = np.eye(3)
print(f"\nIdentity (3x3):\n{identity}")

# Range of values
range_arr = np.arange(0, 10, 2)  # start, stop, step
print(f"\nArange (0 to 10, step 2): {range_arr}")

# Evenly spaced values
linspace = np.linspace(0, 1, 5)  # start, stop, num_points
print(f"Linspace (0 to 1, 5 points): {linspace}")

# Random values (VERY common in ML for initialization)
random_arr = np.random.rand(3, 3)  # uniform [0, 1)
print(f"\nRandom uniform:\n{random_arr}")

random_normal = np.random.randn(3, 3)  # normal distribution (mean=0, std=1)
print(f"\nRandom normal:\n{random_normal}")

# Random integers
random_int = np.random.randint(0, 10, size=(3, 3))
print(f"\nRandom integers:\n{random_int}")


# =============================================================================
# ARRAY PROPERTIES
# =============================================================================

print("\n" + "=" * 60)
print("ARRAY PROPERTIES")
print("=" * 60)

arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
print(f"Array:\n{arr}")

print(f"\nShape: {arr.shape}")        # (3, 4) - 3 rows, 4 columns
print(f"Dimensions: {arr.ndim}")      # 2 - number of dimensions
print(f"Size: {arr.size}")            # 12 - total elements
print(f"Data type: {arr.dtype}")      # int64

# ML Context: Understanding shapes is CRITICAL
# Common shapes:
# - (batch_size, features) - tabular data
# - (batch_size, height, width, channels) - images
# - (batch_size, sequence_length, embedding_dim) - text/NLP


# =============================================================================
# DATA TYPES
# =============================================================================

print("\n" + "=" * 60)
print("DATA TYPES")
print("=" * 60)

# Specify data type (important for memory and precision)
float32_arr = np.array([1, 2, 3], dtype=np.float32)
print(f"float32: {float32_arr}, dtype: {float32_arr.dtype}")

int8_arr = np.array([1, 2, 3], dtype=np.int8)
print(f"int8: {int8_arr}, dtype: {int8_arr.dtype}")

# Convert data type
converted = float32_arr.astype(np.int32)
print(f"Converted to int32: {converted}")

"""
ML Context - Common data types:
- float32: Default for neural network weights (balance of precision & memory)
- float16: For faster training (mixed precision)
- int64: For labels, indices
- int8/uint8: For quantization (model compression)
"""


# =============================================================================
# INDEXING AND SLICING
# =============================================================================

print("\n" + "=" * 60)
print("INDEXING AND SLICING")
print("=" * 60)

arr = np.array([[1, 2, 3, 4], 
                [5, 6, 7, 8], 
                [9, 10, 11, 12]])
print(f"Array:\n{arr}")

# Single element
print(f"\narr[0, 0] = {arr[0, 0]}")  # First row, first column
print(f"arr[1, 2] = {arr[1, 2]}")    # Second row, third column
print(f"arr[-1, -1] = {arr[-1, -1]}") # Last row, last column

# Slicing rows
print(f"\nFirst row: {arr[0, :]}")
print(f"First two rows:\n{arr[:2, :]}")

# Slicing columns
print(f"\nFirst column: {arr[:, 0]}")
print(f"Last two columns:\n{arr[:, -2:]}")

# Submatrix
print(f"\nSubmatrix [0:2, 1:3]:\n{arr[0:2, 1:3]}")

# Boolean indexing (VERY useful for filtering)
print(f"\nElements > 5: {arr[arr > 5]}")

# Fancy indexing
indices = [0, 2]
print(f"Rows 0 and 2:\n{arr[indices]}")


# =============================================================================
# RESHAPING ARRAYS
# =============================================================================

print("\n" + "=" * 60)
print("RESHAPING - Critical for ML!")
print("=" * 60)

# Original array
arr = np.arange(12)
print(f"Original: {arr}, shape: {arr.shape}")

# Reshape to 2D
reshaped_2d = arr.reshape(3, 4)
print(f"\nReshaped to (3, 4):\n{reshaped_2d}")

# Reshape to 3D
reshaped_3d = arr.reshape(2, 2, 3)
print(f"\nReshaped to (2, 2, 3):\n{reshaped_3d}")

# -1 means "figure out this dimension automatically"
auto_reshape = arr.reshape(4, -1)  # -1 becomes 3
print(f"\nAuto reshape (4, -1):\n{auto_reshape}")

# Flatten - convert any array to 1D
flattened = reshaped_2d.flatten()
print(f"\nFlattened: {flattened}")

# Add dimension (needed for batch processing)
arr1d = np.array([1, 2, 3])
print(f"\nOriginal 1D: {arr1d.shape}")  # (3,)

# Add batch dimension at start
batched = arr1d[np.newaxis, :]  # or arr1d.reshape(1, -1)
print(f"With batch dim: {batched.shape}")  # (1, 3)

# Using expand_dims
expanded = np.expand_dims(arr1d, axis=0)
print(f"Expanded: {expanded.shape}")  # (1, 3)

"""
ML Context - Common reshaping:
- Flatten image: (28, 28) → (784,) for simple neural network
- Add batch: (features,) → (1, features) for single prediction
- Image channels: (H, W, C) → (C, H, W) for PyTorch
"""


# =============================================================================
# PRACTICAL EXAMPLE: PREPARE IMAGE DATA
# =============================================================================

print("\n" + "=" * 60)
print("PRACTICAL: Image Data Preparation")
print("=" * 60)

# Simulate a batch of 4 grayscale images, 28x28 pixels
images = np.random.rand(4, 28, 28)
print(f"Batch of images shape: {images.shape}")

# Flatten for simple neural network
flattened_images = images.reshape(4, -1)  # (4, 784)
print(f"Flattened for NN: {flattened_images.shape}")

# Add channel dimension for CNN
# From (batch, height, width) to (batch, channels, height, width)
cnn_images = images[:, np.newaxis, :, :]  # or images.reshape(4, 1, 28, 28)
print(f"For CNN (PyTorch): {cnn_images.shape}")


# =============================================================================
# INTERVIEW QUESTIONS
# =============================================================================

print("\n" + "=" * 60)
print("INTERVIEW QUESTIONS")
print("=" * 60)

print("""
Q1: What is the difference between shape (3,) and (3, 1)?
A: (3,) is a 1D array with 3 elements.
   (3, 1) is a 2D array with 3 rows and 1 column.
   This matters for broadcasting and matrix operations.

Q2: How do you add a batch dimension to an array?
A: Use np.newaxis, reshape, or expand_dims:
   arr[np.newaxis, :]  # Add at start
   arr.reshape(1, -1)  # Same result
   np.expand_dims(arr, axis=0)  # Same result

Q3: Why use float32 instead of float64 in ML?
A: float32 uses half the memory, is faster on GPUs,
   and has sufficient precision for most ML tasks.
   float64 (default Python float) is overkill for ML.

Q4: What does reshape(-1) do?
A: Flattens the array to 1D. The -1 means "calculate
   the size automatically to fit all elements".
""")
