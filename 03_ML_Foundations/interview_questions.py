"""
NumPy Interview Questions & Answers
====================================

30+ questions covering NumPy for ML/AI interviews.
"""

NUMPY_INTERVIEW_QA = """
================================================================================
NUMPY FUNDAMENTALS - Interview Questions
================================================================================

Q1: What is NumPy and why is it important for ML?
--------------------------------------------------------------------------------
A: NumPy (Numerical Python) is a library for numerical computing.

   Importance for ML:
   - Foundation of all ML frameworks (PyTorch, TensorFlow)
   - 50x faster than Python lists for numerical operations
   - Memory efficient (contiguous storage)
   - Supports vectorized operations (no loops)
   - Broadcasting for flexible operations
   - Linear algebra operations essential for neural networks

   Every neural network operation (matrix multiplication, activation) 
   uses NumPy concepts under the hood.

================================================================================

Q2: What is the difference between NumPy array and Python list?
--------------------------------------------------------------------------------
A: 
   | Feature           | NumPy Array        | Python List        |
   |-------------------|--------------------|--------------------|
   | Type              | Homogeneous        | Heterogeneous      |
   | Memory            | Contiguous         | Scattered pointers |
   | Speed             | Much faster        | Slower             |
   | Functionality     | Math operations    | General purpose    |
   | Size              | Fixed after create | Dynamic            |
   | Broadcasting      | Supported          | Not supported      |
   
   ```python
   import numpy as np
   
   # List: mixed types, slower
   lst = [1, 'hello', 3.14]
   
   # NumPy: same type, fast math
   arr = np.array([1, 2, 3])
   arr * 2  # [2, 4, 6] - vectorized!
   ```

================================================================================

Q3: What is array shape and why does it matter?
--------------------------------------------------------------------------------
A: Shape defines the dimensions of an array.

   ```python
   arr = np.array([[1, 2, 3], [4, 5, 6]])
   print(arr.shape)  # (2, 3) - 2 rows, 3 columns
   ```

   Common shapes in ML:
   - (n,): 1D array (vector)
   - (n, m): 2D array (matrix, batch of features)
   - (batch, height, width, channels): Images
   - (batch, sequence, features): Time series/NLP
   
   Shape mismatches cause most ML errors!
   
   Key operations:
   ```python
   arr.reshape(3, 2)     # Change shape
   arr.flatten()         # To 1D
   arr[np.newaxis, :]    # Add dimension
   np.squeeze(arr)       # Remove size-1 dimensions
   ```

================================================================================

Q4: What is broadcasting in NumPy?
--------------------------------------------------------------------------------
A: Broadcasting automatically expands arrays to compatible shapes.

   Rules (compare from right):
   1. Dimensions must be equal, OR
   2. One of them must be 1
   
   ```python
   A = np.array([[1, 2, 3],
                 [4, 5, 6]])      # Shape (2, 3)
   b = np.array([10, 20, 30])    # Shape (3,)
   
   result = A + b  # b broadcasts to (2, 3)
   # [[11, 22, 33],
   #  [14, 25, 36]]
   ```

   ML applications:
   - Adding bias: output = W @ x + b (b broadcasts)
   - Normalization: (x - mean) / std
   - Batch operations
   
   ```python
   # Shape compatibility
   (3, 4) + (4,)    → OK: (4,) broadcasts to (1, 4) then (3, 4)
   (3, 4) + (3, 1)  → OK: (3, 1) broadcasts to (3, 4)
   (3, 4) + (3,)    → ERROR: 4 ≠ 3
   ```

================================================================================

Q5: What is the difference between reshape and resize?
--------------------------------------------------------------------------------
A: 
   reshape(): Returns a view (if possible), doesn't change original
   resize(): Modifies array in-place, can change size

   ```python
   arr = np.array([1, 2, 3, 4, 5, 6])
   
   # reshape - returns new view
   reshaped = arr.reshape(2, 3)
   arr[0] = 99
   print(reshaped[0, 0])  # 99 - same data!
   
   # resize - modifies in place
   arr.resize(2, 3)  # Changes arr directly
   
   # resize can change total size
   arr = np.array([1, 2, 3])
   arr.resize(5)  # [1, 2, 3, 0, 0] - pads with zeros
   ```

================================================================================

Q6: What is the difference between copy and view?
--------------------------------------------------------------------------------
A: 
   View: Shares data with original (changes affect both)
   Copy: Independent data (changes don't affect original)

   ```python
   arr = np.array([1, 2, 3, 4, 5])
   
   # View (slicing usually creates view)
   view = arr[1:4]
   view[0] = 99
   print(arr)  # [1, 99, 3, 4, 5] - Changed!
   
   # Copy (independent)
   copy = arr.copy()
   copy[0] = 100
   print(arr)  # [1, 99, 3, 4, 5] - Unchanged!
   
   # Check if view or copy
   print(view.base is arr)  # True - it's a view
   print(copy.base is arr)  # False - it's a copy
   ```

================================================================================

Q7: What are axis operations in NumPy?
--------------------------------------------------------------------------------
A: Axis specifies the dimension to operate along.

   For 2D array:
   - axis=0: Operate down rows (collapse rows)
   - axis=1: Operate across columns (collapse columns)
   
   ```python
   arr = np.array([[1, 2, 3],
                   [4, 5, 6]])  # Shape (2, 3)
   
   np.sum(arr)           # 21 (all elements)
   np.sum(arr, axis=0)   # [5, 7, 9] - sum each column
   np.sum(arr, axis=1)   # [6, 15] - sum each row
   
   # keepdims for broadcasting
   mean = np.mean(arr, axis=1, keepdims=True)  # [[2], [5]]
   normalized = arr - mean
   ```

   Memory trick: axis=n means "collapse dimension n"

================================================================================

Q8: How do you handle missing values (NaN) in NumPy?
--------------------------------------------------------------------------------
A: Use NaN-safe functions:

   ```python
   arr = np.array([1, 2, np.nan, 4, 5])
   
   # Regular functions fail with NaN
   print(np.mean(arr))      # nan
   
   # Use nan-safe versions
   print(np.nanmean(arr))   # 3.0
   print(np.nansum(arr))    # 12.0
   print(np.nanstd(arr))    # 1.58...
   
   # Check for NaN
   print(np.isnan(arr))     # [False, False, True, False, False]
   print(np.any(np.isnan(arr)))  # True
   
   # Remove NaN
   clean = arr[~np.isnan(arr)]
   
   # Replace NaN
   arr[np.isnan(arr)] = 0
   np.nan_to_num(arr, nan=0.0)
   ```

================================================================================

Q9: What is np.dot vs np.matmul vs @ operator?
--------------------------------------------------------------------------------
A: 
   np.dot: Dot product for 1D, matrix multiplication for 2D
   np.matmul / @: Matrix multiplication (stricter)

   ```python
   # For 1D vectors - all same
   a = np.array([1, 2, 3])
   b = np.array([4, 5, 6])
   np.dot(a, b)   # 32
   np.matmul(a, b)  # 32
   a @ b          # 32
   
   # For 2D - all same
   A = np.array([[1, 2], [3, 4]])
   B = np.array([[5, 6], [7, 8]])
   np.dot(A, B)    # Matrix multiplication
   np.matmul(A, B) # Same
   A @ B           # Same (preferred syntax)
   
   # Difference: broadcasting behavior
   # For 3D+ arrays, matmul/@ broadcast better
   
   # np.dot with 2D and 1D
   np.dot(A, a[:2])  # Matrix-vector multiplication
   ```

   Recommendation: Use @ for matrix multiplication.

================================================================================

Q10: How do you implement element-wise vs matrix operations?
--------------------------------------------------------------------------------
A: 
   Element-wise: *, /, +, - operate on corresponding elements
   Matrix: @ or np.matmul for matrix multiplication

   ```python
   A = np.array([[1, 2], [3, 4]])
   B = np.array([[5, 6], [7, 8]])
   
   # Element-wise operations
   A * B   # [[5, 12], [21, 32]] - multiply elements
   A / B   # [[0.2, 0.33], [0.43, 0.5]]
   A ** 2  # [[1, 4], [9, 16]]
   np.exp(A)  # e^x for each element
   
   # Matrix operations
   A @ B   # [[19, 22], [43, 50]] - matrix multiplication
   A.T     # Transpose
   np.linalg.inv(A)  # Inverse
   np.linalg.det(A)  # Determinant
   ```

================================================================================

Q11: What is the difference between argmax and max?
--------------------------------------------------------------------------------
A: 
   max: Returns the maximum value
   argmax: Returns the INDEX of maximum value

   ```python
   arr = np.array([10, 40, 30, 20])
   
   np.max(arr)     # 40 (the value)
   np.argmax(arr)  # 1 (the index)
   
   # For 2D arrays
   matrix = np.array([[1, 5, 3],
                      [7, 2, 4]])
   
   np.max(matrix)           # 7 (global max)
   np.argmax(matrix)        # 3 (flattened index)
   
   np.max(matrix, axis=0)   # [7, 5, 4] (max per column)
   np.argmax(matrix, axis=0)  # [1, 0, 1] (index per column)
   
   np.max(matrix, axis=1)   # [5, 7] (max per row)
   np.argmax(matrix, axis=1)  # [1, 0] (index per row)
   ```

   ML use: Get predicted class from probabilities
   ```python
   probs = [[0.1, 0.7, 0.2], [0.3, 0.3, 0.4]]
   predicted_classes = np.argmax(probs, axis=1)  # [1, 2]
   ```

================================================================================

Q12: How do you efficiently concatenate arrays?
--------------------------------------------------------------------------------
A: Use np.concatenate, np.vstack, np.hstack:

   ```python
   a = np.array([[1, 2], [3, 4]])
   b = np.array([[5, 6], [7, 8]])
   
   # Vertical stack (along axis 0)
   np.vstack([a, b])
   # [[1, 2], [3, 4], [5, 6], [7, 8]]
   
   # Horizontal stack (along axis 1)
   np.hstack([a, b])
   # [[1, 2, 5, 6], [3, 4, 7, 8]]
   
   # General concatenate
   np.concatenate([a, b], axis=0)  # Same as vstack
   np.concatenate([a, b], axis=1)  # Same as hstack
   
   # For many arrays - preallocate is faster
   # Bad:
   result = np.array([])
   for x in data:
       result = np.concatenate([result, x])  # Slow!
   
   # Good:
   result = np.concatenate(data_list)  # Single operation
   ```

================================================================================

Q13: What is boolean indexing and fancy indexing?
--------------------------------------------------------------------------------
A: 
   Boolean indexing: Select elements using True/False mask
   Fancy indexing: Select elements using integer array

   ```python
   arr = np.array([10, 20, 30, 40, 50])
   
   # Boolean indexing
   mask = arr > 25
   print(mask)      # [False, False, True, True, True]
   print(arr[mask]) # [30, 40, 50]
   
   # Direct condition
   arr[arr > 25]    # [30, 40, 50]
   
   # Fancy indexing
   indices = np.array([0, 2, 4])
   arr[indices]     # [10, 30, 50]
   
   # Combined
   arr[(arr > 15) & (arr < 45)]  # [20, 30, 40]
   
   # 2D example
   matrix = np.array([[1, 2], [3, 4], [5, 6]])
   matrix[[0, 2]]   # [[1, 2], [5, 6]] - rows 0 and 2
   ```

================================================================================

Q14: How do you implement softmax using NumPy?
--------------------------------------------------------------------------------
A: 
   ```python
   def softmax(x, axis=-1):
       '''
       Softmax converts logits to probabilities.
       softmax(x) = exp(x) / sum(exp(x))
       '''
       # Subtract max for numerical stability
       x_max = np.max(x, axis=axis, keepdims=True)
       exp_x = np.exp(x - x_max)
       sum_exp = np.sum(exp_x, axis=axis, keepdims=True)
       return exp_x / sum_exp
   
   # Test
   logits = np.array([[2.0, 1.0, 0.1],
                      [1.0, 2.0, 3.0]])
   probs = softmax(logits)
   print(probs)
   print(np.sum(probs, axis=1))  # [1.0, 1.0]
   ```

   Why subtract max?
   - exp(large number) = infinity (overflow)
   - softmax(x) = softmax(x - c) for any constant c
   - Subtracting max keeps values in safe range

================================================================================

Q15: How do you normalize data using NumPy?
--------------------------------------------------------------------------------
A: 
   ```python
   data = np.array([[1, 100, 0.01],
                    [2, 200, 0.02],
                    [3, 300, 0.03]])
   
   # Min-Max Normalization (scale to [0, 1])
   min_vals = np.min(data, axis=0)
   max_vals = np.max(data, axis=0)
   normalized = (data - min_vals) / (max_vals - min_vals)
   
   # Z-Score Normalization (mean=0, std=1)
   mean = np.mean(data, axis=0)
   std = np.std(data, axis=0)
   standardized = (data - mean) / std
   
   # L2 Normalization (unit length vectors)
   norms = np.linalg.norm(data, axis=1, keepdims=True)
   l2_normalized = data / norms
   ```

================================================================================

Q16: What are NumPy ufuncs?
--------------------------------------------------------------------------------
A: Universal functions (ufuncs) operate element-wise on arrays.

   ```python
   # Built-in ufuncs
   np.add(a, b)      # Same as a + b
   np.multiply(a, b) # Same as a * b
   np.exp(a)         # e^x for each element
   np.log(a)         # ln(x) for each element
   np.sin(a)         # sin(x) for each element
   
   # Ufuncs are fast (implemented in C)
   # They support broadcasting
   # They can use reduce, accumulate
   
   np.add.reduce([1, 2, 3, 4])      # 10 (sum)
   np.add.accumulate([1, 2, 3, 4])  # [1, 3, 6, 10]
   np.multiply.reduce([1, 2, 3, 4]) # 24 (product)
   
   # Create custom ufunc
   from numpy import frompyfunc
   my_func = np.frompyfunc(lambda x: x**2 + 1, 1, 1)
   ```

================================================================================

Q17: How do you generate random numbers for ML?
--------------------------------------------------------------------------------
A: 
   ```python
   # Set seed for reproducibility
   np.random.seed(42)
   
   # Or use new-style Generator
   rng = np.random.default_rng(42)
   
   # Uniform distribution [0, 1)
   np.random.rand(3, 3)
   rng.random((3, 3))
   
   # Normal distribution (mean=0, std=1)
   np.random.randn(3, 3)
   rng.standard_normal((3, 3))
   
   # Specific distribution
   np.random.normal(mean, std, size)
   np.random.uniform(low, high, size)
   
   # Random integers
   np.random.randint(0, 10, size=(3, 3))
   
   # Shuffle
   np.random.shuffle(arr)  # In-place
   np.random.permutation(arr)  # Returns copy
   
   # Random choice
   np.random.choice([1, 2, 3, 4], size=2, replace=False)
   
   # ML use: Weight initialization
   weights = np.random.randn(784, 256) * np.sqrt(2.0 / 784)  # Xavier
   ```

================================================================================

Q18: What is np.where and how is it used?
--------------------------------------------------------------------------------
A: np.where is a conditional selection/replacement function.

   ```python
   arr = np.array([1, 2, 3, 4, 5])
   
   # Basic: indices where condition is True
   np.where(arr > 3)  # (array([3, 4]),)
   
   # With replacement values
   np.where(arr > 3, arr, 0)  # [0, 0, 0, 4, 5]
   # If condition True, use arr; else use 0
   
   np.where(arr > 3, 'big', 'small')
   # ['small', 'small', 'small', 'big', 'big']
   
   # ML use: ReLU implementation
   def relu(x):
       return np.where(x > 0, x, 0)
   
   # Leaky ReLU
   def leaky_relu(x, alpha=0.01):
       return np.where(x > 0, x, alpha * x)
   ```

================================================================================

Q19: How do you work with multidimensional arrays efficiently?
--------------------------------------------------------------------------------
A: 
   ```python
   # Create multidimensional
   arr3d = np.zeros((2, 3, 4))  # 2 matrices of 3x4
   
   # Indexing
   arr3d[0]        # First 3x4 matrix
   arr3d[0, 1]     # Second row of first matrix
   arr3d[0, 1, 2]  # Specific element
   arr3d[:, :, 0]  # First column of all matrices
   
   # Reshape for ML
   images = np.random.rand(100, 28, 28)  # 100 images
   
   # Flatten for FC layer
   flat = images.reshape(100, -1)  # (100, 784)
   
   # Add channel dimension for CNN
   cnn_input = images[:, np.newaxis, :, :]  # (100, 1, 28, 28)
   
   # Transpose dimensions
   np.transpose(arr, (2, 0, 1))  # Reorder axes
   arr.swapaxes(0, 2)  # Swap specific axes
   ```

================================================================================

Q20: What is einsum and when should you use it?
--------------------------------------------------------------------------------
A: einsum (Einstein summation) is a powerful tool for complex array operations.

   ```python
   # Matrix multiplication
   np.einsum('ij,jk->ik', A, B)  # Same as A @ B
   
   # Dot product
   np.einsum('i,i->', a, b)  # Same as np.dot(a, b)
   
   # Outer product
   np.einsum('i,j->ij', a, b)  # Same as np.outer(a, b)
   
   # Batch matrix multiplication
   np.einsum('bij,bjk->bik', A, B)
   
   # Trace (sum of diagonal)
   np.einsum('ii->', A)  # Same as np.trace(A)
   
   # Transpose
   np.einsum('ij->ji', A)  # Same as A.T
   
   # Sum over axis
   np.einsum('ij->i', A)  # Sum over columns (axis 1)
   ```

   Use einsum when:
   - Complex tensor operations
   - Attention mechanism implementation
   - Avoiding intermediate arrays (memory efficient)

================================================================================

Q21: How do you save and load NumPy arrays?
--------------------------------------------------------------------------------
A: 
   ```python
   arr = np.array([1, 2, 3, 4, 5])
   
   # Single array
   np.save('array.npy', arr)
   loaded = np.load('array.npy')
   
   # Multiple arrays
   np.savez('arrays.npz', a=arr1, b=arr2)
   data = np.load('arrays.npz')
   arr1 = data['a']
   arr2 = data['b']
   
   # Compressed
   np.savez_compressed('arrays.npz', a=arr1, b=arr2)
   
   # Text format
   np.savetxt('array.txt', arr, delimiter=',')
   loaded = np.loadtxt('array.txt', delimiter=',')
   
   # Memory mapping (large files)
   large_arr = np.memmap('large.dat', dtype='float32', 
                          mode='r', shape=(1000000,))
   ```

================================================================================

Q22: What are common pitfalls when using NumPy?
--------------------------------------------------------------------------------
A: 
   1. VIEWS VS COPIES:
   ```python
   arr = np.array([1, 2, 3])
   view = arr[1:]
   view[0] = 99  # Changes arr too!
   # Fix: view = arr[1:].copy()
   ```
   
   2. INTEGER DIVISION:
   ```python
   # NumPy follows dtype
   a = np.array([1, 2, 3])  # int64
   a / 2  # [0.5, 1.0, 1.5] - OK in NumPy
   a // 2  # [0, 1, 1] - Integer division
   ```
   
   3. BROADCASTING MISTAKES:
   ```python
   a = np.array([[1], [2], [3]])  # (3, 1)
   b = np.array([1, 2])           # (2,)
   a + b  # (3, 2) - might not be intended!
   ```
   
   4. BOOLEAN INDEXING CREATES COPY:
   ```python
   arr = np.array([1, 2, 3, 4])
   arr[arr > 2] = 0  # OK - modifies arr
   filtered = arr[arr > 0]  # This is a copy
   filtered[0] = 99  # Doesn't change arr
   ```
   
   5. NAN PROPAGATION:
   ```python
   arr = np.array([1, np.nan, 3])
   np.mean(arr)  # nan
   np.nanmean(arr)  # 2.0
   ```

================================================================================

Q23: How do you implement cosine similarity?
--------------------------------------------------------------------------------
A: 
   ```python
   def cosine_similarity(a, b):
       '''
       Cosine similarity measures angle between vectors.
       Range: [-1, 1] where 1 = same direction
       '''
       dot_product = np.dot(a, b)
       norm_a = np.linalg.norm(a)
       norm_b = np.linalg.norm(b)
       return dot_product / (norm_a * norm_b)
   
   # Batch version
   def batch_cosine_similarity(A, B):
       '''
       A: (n, d) - n vectors of dimension d
       B: (m, d) - m vectors of dimension d
       Returns: (n, m) similarity matrix
       '''
       A_norm = A / np.linalg.norm(A, axis=1, keepdims=True)
       B_norm = B / np.linalg.norm(B, axis=1, keepdims=True)
       return A_norm @ B_norm.T
   
   # Test
   a = np.array([1, 2, 3])
   b = np.array([2, 4, 6])  # Same direction
   print(cosine_similarity(a, b))  # 1.0
   ```

================================================================================

Q24: How do you find the k-nearest neighbors using NumPy?
--------------------------------------------------------------------------------
A: 
   ```python
   def knn(query, data, k=5):
       '''
       Find k nearest neighbors using Euclidean distance.
       
       query: (d,) single query vector
       data: (n, d) n vectors of dimension d
       '''
       # Compute distances
       distances = np.linalg.norm(data - query, axis=1)
       
       # Get k smallest indices
       k_indices = np.argpartition(distances, k)[:k]
       
       # Sort those k by distance
       k_indices = k_indices[np.argsort(distances[k_indices])]
       
       return k_indices, distances[k_indices]
   
   # Test
   data = np.random.rand(100, 10)
   query = np.random.rand(10)
   indices, dists = knn(query, data, k=5)
   ```

================================================================================

Q25: What is the difference between C-order and Fortran-order?
--------------------------------------------------------------------------------
A: Memory layout affects performance.

   C-order (row-major): Elements in a row are contiguous
   Fortran-order (column-major): Elements in a column are contiguous
   
   ```python
   # C-order (default)
   c_arr = np.array([[1, 2, 3], [4, 5, 6]], order='C')
   # Memory: 1, 2, 3, 4, 5, 6
   
   # Fortran-order
   f_arr = np.array([[1, 2, 3], [4, 5, 6]], order='F')
   # Memory: 1, 4, 2, 5, 3, 6
   
   # Check order
   print(c_arr.flags['C_CONTIGUOUS'])  # True
   print(f_arr.flags['F_CONTIGUOUS'])  # True
   
   # Performance: iterate in memory order
   # For C-order: iterate rows (axis 1 inner loop)
   # For F-order: iterate columns (axis 0 inner loop)
   ```

================================================================================
"""

def print_qa():
    print(NUMPY_INTERVIEW_QA)

if __name__ == "__main__":
    print("NumPy Interview Questions - 25 Q&A")
    print("Run print_qa() to see all questions")
