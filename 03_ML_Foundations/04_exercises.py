"""
NumPy Exercises
================

Practice these exercises to solidify your NumPy skills.
Try to solve without looking at solutions first!
"""

import numpy as np

# =============================================================================
# EXERCISE 1: Array Creation and Manipulation
# =============================================================================

print("=" * 60)
print("EXERCISE 1: Array Creation")
print("=" * 60)

"""
Task: Create the following arrays WITHOUT using np.array() with explicit values:
1. A 5x5 matrix of zeros
2. A 5x5 identity matrix
3. A 3x3 matrix filled with 7s
4. A 1D array from 10 to 50 (inclusive) with step 5
5. A 4x4 matrix with random integers from 1 to 10
"""

# YOUR CODE HERE
# zeros_5x5 = ...
# identity_5x5 = ...
# sevens_3x3 = ...
# range_array = ...
# random_matrix = ...


# Solution (uncomment to verify)
# zeros_5x5 = np.zeros((5, 5))
# identity_5x5 = np.eye(5)
# sevens_3x3 = np.full((3, 3), 7)
# range_array = np.arange(10, 51, 5)
# random_matrix = np.random.randint(1, 11, size=(4, 4))


# =============================================================================
# EXERCISE 2: Indexing and Slicing
# =============================================================================

print("\n" + "=" * 60)
print("EXERCISE 2: Indexing and Slicing")
print("=" * 60)

matrix = np.arange(1, 26).reshape(5, 5)
print(f"Matrix:\n{matrix}")

"""
Tasks:
1. Get the element at row 2, column 3
2. Get the last row
3. Get the first two columns
4. Get the 2x2 submatrix from the center
5. Get all elements greater than 15
"""

# YOUR CODE HERE
# element = ...
# last_row = ...
# first_two_cols = ...
# center_2x2 = ...
# greater_15 = ...


# Solution
# element = matrix[2, 3]  # 14
# last_row = matrix[-1, :]  # [21, 22, 23, 24, 25]
# first_two_cols = matrix[:, :2]
# center_2x2 = matrix[1:3, 1:3]  # [[7, 8], [12, 13]]
# greater_15 = matrix[matrix > 15]


# =============================================================================
# EXERCISE 3: Broadcasting
# =============================================================================

print("\n" + "=" * 60)
print("EXERCISE 3: Broadcasting")
print("=" * 60)

"""
Task 1: Normalize each row of the matrix to have mean 0 and std 1
"""

data = np.array([[10, 20, 30],
                 [40, 50, 60],
                 [70, 80, 90]])

# YOUR CODE HERE
# row_means = ...
# row_stds = ...
# normalized = ...


# Solution
# row_means = np.mean(data, axis=1, keepdims=True)
# row_stds = np.std(data, axis=1, keepdims=True)
# normalized = (data - row_means) / row_stds


"""
Task 2: Add a different value to each column
"""
# Add [100, 200, 300] to columns 0, 1, 2 respectively

# YOUR CODE HERE
# col_values = np.array([100, 200, 300])
# result = ...

# Solution
# result = data + col_values


# =============================================================================
# EXERCISE 4: Implement Activation Functions
# =============================================================================

print("\n" + "=" * 60)
print("EXERCISE 4: Implement Activation Functions")
print("=" * 60)

"""
Implement these activation functions used in neural networks:
1. Sigmoid: σ(x) = 1 / (1 + e^(-x))
2. ReLU: relu(x) = max(0, x)
3. Leaky ReLU: lrelu(x) = x if x > 0 else 0.01 * x
4. Tanh: tanh(x) = (e^x - e^(-x)) / (e^x + e^(-x))
"""

def sigmoid(x):
    # YOUR CODE HERE
    pass


def relu(x):
    # YOUR CODE HERE
    pass


def leaky_relu(x, alpha=0.01):
    # YOUR CODE HERE
    pass


def tanh(x):
    # YOUR CODE HERE
    pass


# Solutions
def sigmoid_solution(x):
    return 1 / (1 + np.exp(-x))

def relu_solution(x):
    return np.maximum(0, x)

def leaky_relu_solution(x, alpha=0.01):
    return np.where(x > 0, x, alpha * x)

def tanh_solution(x):
    return np.tanh(x)  # NumPy has it built-in!

# Test
test_input = np.array([-2, -1, 0, 1, 2])
print(f"Input: {test_input}")
print(f"Sigmoid: {sigmoid_solution(test_input)}")
print(f"ReLU: {relu_solution(test_input)}")
print(f"Leaky ReLU: {leaky_relu_solution(test_input)}")
print(f"Tanh: {tanh_solution(test_input)}")


# =============================================================================
# EXERCISE 5: Implement Softmax
# =============================================================================

print("\n" + "=" * 60)
print("EXERCISE 5: Implement Softmax")
print("=" * 60)

"""
Implement softmax function for a batch of logits.
Input shape: (batch_size, num_classes)
Output: Same shape, each row sums to 1

Remember to subtract max for numerical stability!
"""

def softmax(logits):
    """
    Args:
        logits: numpy array of shape (batch_size, num_classes)
    Returns:
        probabilities: same shape, each row sums to 1
    """
    # YOUR CODE HERE
    pass


# Solution
def softmax_solution(logits):
    # Subtract max for numerical stability
    exp_logits = np.exp(logits - np.max(logits, axis=1, keepdims=True))
    return exp_logits / np.sum(exp_logits, axis=1, keepdims=True)


# Test
test_logits = np.array([[1.0, 2.0, 3.0],
                        [5.0, 4.0, 3.0]])
probs = softmax_solution(test_logits)
print(f"Logits:\n{test_logits}")
print(f"\nSoftmax:\n{probs}")
print(f"Row sums: {np.sum(probs, axis=1)}")


# =============================================================================
# EXERCISE 6: Implement Cross-Entropy Loss
# =============================================================================

print("\n" + "=" * 60)
print("EXERCISE 6: Implement Cross-Entropy Loss")
print("=" * 60)

"""
Cross-entropy loss for classification:
L = -sum(y_true * log(y_pred))

For one-hot labels: L = -log(p_correct_class)
"""

def cross_entropy_loss(predictions, labels):
    """
    Args:
        predictions: (batch_size, num_classes) - softmax probabilities
        labels: (batch_size,) - integer class labels
    Returns:
        loss: scalar - average loss over batch
    """
    # YOUR CODE HERE
    pass


# Solution
def cross_entropy_loss_solution(predictions, labels):
    batch_size = predictions.shape[0]
    # Get probability of correct class for each sample
    correct_probs = predictions[np.arange(batch_size), labels]
    # Clip to avoid log(0)
    correct_probs = np.clip(correct_probs, 1e-10, 1.0)
    # Compute loss
    loss = -np.mean(np.log(correct_probs))
    return loss


# Test
preds = np.array([[0.7, 0.2, 0.1],
                  [0.1, 0.8, 0.1],
                  [0.2, 0.2, 0.6]])
labels = np.array([0, 1, 2])  # Correct classes
loss = cross_entropy_loss_solution(preds, labels)
print(f"Predictions:\n{preds}")
print(f"Labels: {labels}")
print(f"Cross-entropy loss: {loss:.4f}")


# =============================================================================
# EXERCISE 7: Compute Accuracy
# =============================================================================

print("\n" + "=" * 60)
print("EXERCISE 7: Compute Accuracy")
print("=" * 60)

"""
Given model predictions and true labels, compute accuracy.
"""

def compute_accuracy(predictions, labels):
    """
    Args:
        predictions: (batch_size, num_classes) - raw scores or probabilities
        labels: (batch_size,) - true class labels
    Returns:
        accuracy: float between 0 and 1
    """
    # YOUR CODE HERE
    pass


# Solution
def compute_accuracy_solution(predictions, labels):
    predicted_classes = np.argmax(predictions, axis=1)
    correct = np.sum(predicted_classes == labels)
    return correct / len(labels)


# Test
preds = np.array([[2.1, 0.5, 0.3],
                  [0.2, 3.1, 0.4],
                  [0.1, 0.2, 2.8],
                  [1.5, 0.5, 0.3]])
labels = np.array([0, 1, 2, 0])
accuracy = compute_accuracy_solution(preds, labels)
print(f"Predicted classes: {np.argmax(preds, axis=1)}")
print(f"True labels: {labels}")
print(f"Accuracy: {accuracy:.2%}")


# =============================================================================
# EXERCISE 8: Mini-Batch Processing
# =============================================================================

print("\n" + "=" * 60)
print("EXERCISE 8: Mini-Batch Processing")
print("=" * 60)

"""
Create a function that yields mini-batches from a dataset.
This is exactly what DataLoader does in PyTorch!
"""

def create_batches(X, y, batch_size, shuffle=True):
    """
    Generator that yields batches of (X, y).
    
    Args:
        X: Features array (num_samples, num_features)
        y: Labels array (num_samples,)
        batch_size: Number of samples per batch
        shuffle: Whether to shuffle data
    
    Yields:
        (X_batch, y_batch) tuples
    """
    # YOUR CODE HERE
    pass


# Solution
def create_batches_solution(X, y, batch_size, shuffle=True):
    num_samples = X.shape[0]
    indices = np.arange(num_samples)
    
    if shuffle:
        np.random.shuffle(indices)
    
    for start in range(0, num_samples, batch_size):
        end = min(start + batch_size, num_samples)
        batch_indices = indices[start:end]
        yield X[batch_indices], y[batch_indices]


# Test
X = np.arange(20).reshape(10, 2)
y = np.array([0, 0, 0, 1, 1, 1, 2, 2, 2, 0])

print("Batches:")
for i, (X_batch, y_batch) in enumerate(create_batches_solution(X, y, batch_size=3)):
    print(f"  Batch {i+1}: X shape={X_batch.shape}, y={y_batch}")


# =============================================================================
# EXERCISE 9: Confusion Matrix
# =============================================================================

print("\n" + "=" * 60)
print("EXERCISE 9: Confusion Matrix")
print("=" * 60)

"""
Implement a confusion matrix from predictions and labels.
confusion_matrix[i, j] = count of samples with true label i, predicted as j
"""

def confusion_matrix(predictions, labels, num_classes):
    """
    Args:
        predictions: (num_samples,) - predicted class labels
        labels: (num_samples,) - true class labels
        num_classes: number of classes
    Returns:
        matrix: (num_classes, num_classes) confusion matrix
    """
    # YOUR CODE HERE
    pass


# Solution
def confusion_matrix_solution(predictions, labels, num_classes):
    matrix = np.zeros((num_classes, num_classes), dtype=int)
    for true, pred in zip(labels, predictions):
        matrix[true, pred] += 1
    return matrix


# Test
preds = np.array([0, 1, 1, 2, 0, 2, 1, 0, 2, 1])
labels = np.array([0, 1, 0, 2, 0, 1, 1, 0, 2, 2])
cm = confusion_matrix_solution(preds, labels, 3)
print(f"Predictions: {preds}")
print(f"Labels:      {labels}")
print(f"\nConfusion Matrix:\n{cm}")
print("\nRows=True, Cols=Predicted")


# =============================================================================
# EXERCISE 10: Implement Simple Neural Network Forward Pass
# =============================================================================

print("\n" + "=" * 60)
print("EXERCISE 10: Simple Neural Network")
print("=" * 60)

"""
Implement a simple 2-layer neural network forward pass:
Layer 1: Linear (input_dim -> hidden_dim) + ReLU
Layer 2: Linear (hidden_dim -> output_dim) + Softmax
"""

def neural_network_forward(X, W1, b1, W2, b2):
    """
    Args:
        X: Input (batch_size, input_dim)
        W1: Weights for layer 1 (input_dim, hidden_dim)
        b1: Bias for layer 1 (hidden_dim,)
        W2: Weights for layer 2 (hidden_dim, output_dim)
        b2: Bias for layer 2 (output_dim,)
    
    Returns:
        output: Probabilities (batch_size, output_dim)
        cache: Intermediate values for backprop (optional)
    """
    # YOUR CODE HERE
    pass


# Solution
def neural_network_forward_solution(X, W1, b1, W2, b2):
    # Layer 1: Linear + ReLU
    z1 = X @ W1 + b1
    a1 = np.maximum(0, z1)  # ReLU
    
    # Layer 2: Linear + Softmax
    z2 = a1 @ W2 + b2
    exp_z2 = np.exp(z2 - np.max(z2, axis=1, keepdims=True))
    output = exp_z2 / np.sum(exp_z2, axis=1, keepdims=True)
    
    return output


# Test
np.random.seed(42)
batch_size, input_dim, hidden_dim, output_dim = 4, 3, 5, 2

X = np.random.randn(batch_size, input_dim)
W1 = np.random.randn(input_dim, hidden_dim) * 0.1
b1 = np.zeros(hidden_dim)
W2 = np.random.randn(hidden_dim, output_dim) * 0.1
b2 = np.zeros(output_dim)

output = neural_network_forward_solution(X, W1, b1, W2, b2)
print(f"Input shape: {X.shape}")
print(f"Output shape: {output.shape}")
print(f"\nOutput (probabilities):\n{output}")
print(f"Row sums: {np.sum(output, axis=1)}")
