"""
🔥 PYTORCH FUNDAMENTALS
========================

PyTorch basics for GenAI - tensors, autograd, neural networks.
Essential for understanding how LLMs work under the hood.
"""

import numpy as np

print("=" * 70)
print("🔥 PYTORCH FUNDAMENTALS")
print("=" * 70)

# =============================================================================
# 1. TENSORS - The Foundation
# =============================================================================

print("\n" + "=" * 70)
print("1. TENSORS - The Foundation")
print("=" * 70)

TENSORS = """
WHAT ARE TENSORS?
=================
Tensors are multi-dimensional arrays (like NumPy arrays but with GPU support).

Dimensions:
- 0D: Scalar (single number)
- 1D: Vector [1, 2, 3]
- 2D: Matrix [[1,2], [3,4]]
- 3D: Batch of matrices (images, sequences)
- 4D: Batch of images (batch, channels, height, width)

In LLMs:
- Embeddings: (batch_size, seq_len, hidden_dim) - 3D
- Attention: (batch_size, num_heads, seq_len, seq_len) - 4D
"""
print(TENSORS)

PYTORCH_CODE = '''
import torch

# =================== Creating Tensors ===================

# From Python list
x = torch.tensor([1, 2, 3])
print(f"From list: {x}")

# Zeros and ones
zeros = torch.zeros(3, 4)      # 3x4 matrix of zeros
ones = torch.ones(2, 3, 4)     # 2x3x4 tensor of ones

# Random tensors (common for initialization)
rand = torch.rand(2, 3)        # Uniform [0, 1)
randn = torch.randn(2, 3)      # Normal (0, 1)

# Like NumPy
arange = torch.arange(0, 10, 2)  # [0, 2, 4, 6, 8]
linspace = torch.linspace(0, 1, 5)  # 5 evenly spaced

# From NumPy (shares memory!)
np_array = np.array([1, 2, 3])
tensor = torch.from_numpy(np_array)

# =================== Tensor Properties ===================

x = torch.randn(2, 3, 4)
print(f"Shape: {x.shape}")       # torch.Size([2, 3, 4])
print(f"Dtype: {x.dtype}")       # torch.float32
print(f"Device: {x.device}")     # cpu or cuda:0
print(f"Ndim: {x.ndim}")         # 3

# =================== GPU Operations ===================

# Move to GPU (if available)
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
x = x.to(device)

# Or create directly on GPU
x_gpu = torch.randn(2, 3, device='cuda')

# =================== Reshaping ===================

x = torch.arange(12)
print(f"Original: {x.shape}")    # [12]

# Reshape
x = x.reshape(3, 4)              # [3, 4]
x = x.view(2, 6)                 # [2, 6] - must be contiguous

# Add/remove dimensions
x = x.unsqueeze(0)               # [1, 2, 6]
x = x.squeeze(0)                 # [2, 6]

# Flatten
x = x.flatten()                  # [12]

# =================== Indexing ===================

x = torch.randn(3, 4, 5)

# Basic indexing
first = x[0]                     # First element, shape [4, 5]
element = x[0, 1, 2]             # Single element

# Slicing
subset = x[:, :2, :]             # All, first 2, all
subset = x[..., -1]              # Last element in last dim

# Boolean indexing
mask = x > 0
positive = x[mask]

# =================== Operations ===================

a = torch.tensor([1, 2, 3], dtype=torch.float32)
b = torch.tensor([4, 5, 6], dtype=torch.float32)

# Element-wise
add = a + b                      # [5, 7, 9]
mul = a * b                      # [4, 10, 18]
pow = a ** 2                     # [1, 4, 9]

# Reduction
sum_val = a.sum()                # 6
mean_val = a.mean()              # 2
max_val, max_idx = a.max(dim=0)  # value and index

# Matrix multiplication
A = torch.randn(2, 3)
B = torch.randn(3, 4)
C = A @ B                        # [2, 4]
C = torch.matmul(A, B)           # Same
C = torch.mm(A, B)               # Same for 2D

# Batch matrix multiplication
batch_A = torch.randn(32, 2, 3)
batch_B = torch.randn(32, 3, 4)
batch_C = torch.bmm(batch_A, batch_B)  # [32, 2, 4]
'''
print(PYTORCH_CODE)

# =============================================================================
# 2. AUTOGRAD - Automatic Differentiation
# =============================================================================

print("\n" + "=" * 70)
print("2. AUTOGRAD - Automatic Differentiation")
print("=" * 70)

AUTOGRAD = """
WHY AUTOGRAD?
=============
Autograd automatically computes gradients for backpropagation.
This is how neural networks learn!

Key Concepts:
- requires_grad=True: Track operations for gradient computation
- .backward(): Compute gradients
- .grad: Access computed gradients
- torch.no_grad(): Disable gradient tracking (inference)
"""
print(AUTOGRAD)

AUTOGRAD_CODE = '''
import torch

# =================== Basic Gradient ===================

x = torch.tensor([1.0, 2.0, 3.0], requires_grad=True)
y = x ** 2       # y = x^2
z = y.sum()      # z = sum(x^2)

z.backward()     # Compute gradients
print(f"x.grad: {x.grad}")  # [2, 4, 6] (derivative of x^2 is 2x)

# =================== Neural Network Example ===================

# Simple linear layer: y = Wx + b
W = torch.randn(3, 2, requires_grad=True)
b = torch.randn(2, requires_grad=True)
x = torch.randn(5, 3)  # 5 samples, 3 features

# Forward pass
y = x @ W + b          # [5, 2]
loss = y.mean()

# Backward pass
loss.backward()

print(f"W.grad shape: {W.grad.shape}")  # [3, 2]
print(f"b.grad shape: {b.grad.shape}")  # [2]

# =================== No Grad Context ===================

# For inference (saves memory, faster)
with torch.no_grad():
    y_pred = x @ W + b
    # No gradients computed

# Or as decorator
@torch.no_grad()
def inference(x, W, b):
    return x @ W + b

# =================== Gradient Accumulation ===================

# Gradients accumulate by default!
x = torch.tensor([1.0], requires_grad=True)

for i in range(3):
    y = x ** 2
    y.backward()
    print(f"After iteration {i+1}: x.grad = {x.grad}")  # Accumulates!

# Reset gradients
x.grad.zero_()  # or optimizer.zero_grad()

# =================== Detach ===================

# Stop gradient flow
x = torch.randn(3, requires_grad=True)
y = x * 2
z = y.detach()  # z doesn't require grad
# z.backward()  # Error! No grad
'''
print(AUTOGRAD_CODE)

# =============================================================================
# 3. NEURAL NETWORKS (nn.Module)
# =============================================================================

print("\n" + "=" * 70)
print("3. NEURAL NETWORKS (nn.Module)")
print("=" * 70)

NN_CODE = '''
import torch
import torch.nn as nn
import torch.nn.functional as F

# =================== Basic Neural Network ===================

class SimpleNet(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super().__init__()
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.fc2 = nn.Linear(hidden_dim, output_dim)
    
    def forward(self, x):
        x = F.relu(self.fc1(x))
        x = self.fc2(x)
        return x

# Create and use
model = SimpleNet(784, 128, 10)
x = torch.randn(32, 784)  # Batch of 32
output = model(x)         # [32, 10]

# =================== Common Layers ===================

# Linear (fully connected)
linear = nn.Linear(in_features=100, out_features=50)

# Activation functions
relu = nn.ReLU()
sigmoid = nn.Sigmoid()
softmax = nn.Softmax(dim=-1)
gelu = nn.GELU()  # Used in Transformers!

# Normalization
layer_norm = nn.LayerNorm(768)  # Used in Transformers!
batch_norm = nn.BatchNorm1d(128)

# Dropout
dropout = nn.Dropout(p=0.1)

# Embedding (critical for LLMs!)
embedding = nn.Embedding(num_embeddings=50000, embedding_dim=768)
# Usage: token_ids → embedding vectors

# =================== Transformer Components ===================

class TransformerBlock(nn.Module):
    """Single transformer block (like in GPT)."""
    
    def __init__(self, d_model, num_heads, d_ff, dropout=0.1):
        super().__init__()
        
        # Multi-head attention
        self.attention = nn.MultiheadAttention(
            embed_dim=d_model,
            num_heads=num_heads,
            dropout=dropout,
            batch_first=True
        )
        
        # Feed-forward network
        self.ffn = nn.Sequential(
            nn.Linear(d_model, d_ff),
            nn.GELU(),
            nn.Linear(d_ff, d_model),
            nn.Dropout(dropout)
        )
        
        # Layer normalization
        self.norm1 = nn.LayerNorm(d_model)
        self.norm2 = nn.LayerNorm(d_model)
        self.dropout = nn.Dropout(dropout)
    
    def forward(self, x, mask=None):
        # Self-attention with residual
        attn_out, _ = self.attention(x, x, x, attn_mask=mask)
        x = self.norm1(x + self.dropout(attn_out))
        
        # FFN with residual
        ffn_out = self.ffn(x)
        x = self.norm2(x + ffn_out)
        
        return x

# =================== Model Summary ===================

def count_parameters(model):
    """Count trainable parameters."""
    return sum(p.numel() for p in model.parameters() if p.requires_grad)

model = SimpleNet(784, 128, 10)
print(f"Parameters: {count_parameters(model):,}")
# Parameters: 101,770

# =================== Save/Load Model ===================

# Save
torch.save(model.state_dict(), 'model.pth')

# Load
model = SimpleNet(784, 128, 10)
model.load_state_dict(torch.load('model.pth'))
model.eval()  # Set to evaluation mode
'''
print(NN_CODE)

# =============================================================================
# 4. TRAINING LOOP
# =============================================================================

print("\n" + "=" * 70)
print("4. TRAINING LOOP")
print("=" * 70)

TRAINING_CODE = '''
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset

# =================== Complete Training Loop ===================

# Hyperparameters
learning_rate = 0.001
batch_size = 32
epochs = 10

# Model, loss, optimizer
model = SimpleNet(784, 128, 10)
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=learning_rate)

# DataLoader
X_train = torch.randn(1000, 784)
y_train = torch.randint(0, 10, (1000,))
dataset = TensorDataset(X_train, y_train)
dataloader = DataLoader(dataset, batch_size=batch_size, shuffle=True)

# Training loop
for epoch in range(epochs):
    model.train()  # Training mode
    total_loss = 0
    
    for batch_X, batch_y in dataloader:
        # Forward pass
        outputs = model(batch_X)
        loss = criterion(outputs, batch_y)
        
        # Backward pass
        optimizer.zero_grad()  # Clear gradients!
        loss.backward()
        optimizer.step()
        
        total_loss += loss.item()
    
    avg_loss = total_loss / len(dataloader)
    print(f"Epoch {epoch+1}/{epochs}, Loss: {avg_loss:.4f}")

# =================== Evaluation ===================

model.eval()  # Evaluation mode (disables dropout, etc.)
with torch.no_grad():
    outputs = model(X_test)
    _, predicted = outputs.max(1)
    accuracy = (predicted == y_test).float().mean()
    print(f"Accuracy: {accuracy:.4f}")

# =================== Learning Rate Scheduler ===================

scheduler = optim.lr_scheduler.StepLR(optimizer, step_size=5, gamma=0.1)

for epoch in range(epochs):
    # ... training ...
    scheduler.step()  # Update learning rate

# Other schedulers
scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs)
scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, patience=3)

# =================== Mixed Precision Training ===================

from torch.cuda.amp import autocast, GradScaler

scaler = GradScaler()

for batch_X, batch_y in dataloader:
    optimizer.zero_grad()
    
    # Forward with autocast
    with autocast():
        outputs = model(batch_X)
        loss = criterion(outputs, batch_y)
    
    # Backward with scaler
    scaler.scale(loss).backward()
    scaler.step(optimizer)
    scaler.update()
'''
print(TRAINING_CODE)

# =============================================================================
# 5. KEY PYTORCH INTERVIEW QUESTIONS
# =============================================================================

print("\n" + "=" * 70)
print("5. KEY PYTORCH INTERVIEW QUESTIONS")
print("=" * 70)

QUESTIONS = """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1: What is the difference between torch.Tensor and torch.tensor()?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
- torch.Tensor: Class, creates tensor with default dtype (float32)
- torch.tensor(): Function, infers dtype from data

# torch.Tensor always float32
x = torch.Tensor([1, 2, 3])  # float32

# torch.tensor infers type
x = torch.tensor([1, 2, 3])  # int64 (inferred)
x = torch.tensor([1.0, 2.0])  # float32 (inferred)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q2: What is model.train() vs model.eval()?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
- model.train(): Training mode - dropout active, batch norm uses batch stats
- model.eval(): Evaluation mode - dropout disabled, batch norm uses running stats

Always use model.eval() + torch.no_grad() for inference!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q3: Why do we need optimizer.zero_grad()?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
PyTorch accumulates gradients by default. Without zero_grad(), gradients from
previous batches add to current gradients, causing incorrect updates.

# Wrong:
loss.backward()  # Gradients accumulate!

# Correct:
optimizer.zero_grad()
loss.backward()
optimizer.step()

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q4: What is the difference between view() and reshape()?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
- view(): Requires contiguous memory, shares storage
- reshape(): Works on non-contiguous, may copy

# Use reshape() when unsure about contiguity
x = x.reshape(2, 3)  # Always works
x = x.view(2, 3)     # May fail if non-contiguous

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q5: Explain nn.Embedding and its use in LLMs.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
nn.Embedding is a lookup table that maps token IDs to dense vectors.

embedding = nn.Embedding(50000, 768)  # Vocab size 50K, dim 768

# Input: token IDs [batch_size, seq_len]
token_ids = torch.tensor([[101, 2054, 2003, 102]])  # "What is"

# Output: vectors [batch_size, seq_len, embed_dim]
vectors = embedding(token_ids)  # [1, 4, 768]

This is the FIRST layer in every LLM!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q6: What is gradient clipping and why is it used?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ANSWER:
Gradient clipping prevents exploding gradients by limiting gradient magnitudes.

# Clip by norm
torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)

# Clip by value
torch.nn.utils.clip_grad_value_(model.parameters(), clip_value=0.5)

Essential for training LLMs and RNNs!
"""
print(QUESTIONS)

print("\n" + "=" * 70)
print("✅ PyTorch Fundamentals Complete!")
print("=" * 70)
