# 🧠 Deep Learning & PyTorch

> Neural networks and PyTorch for GenAI

---

## 📚 Contents

| File | Topics |
|------|--------|
| `01_pytorch_fundamentals.py` | PyTorch basics |
| `interview_questions.py` | 30+ DL Q&A |

---

## 🔥 PyTorch Essentials

### Tensors
```python
import torch

# Create tensors
x = torch.tensor([1, 2, 3])
x = torch.zeros(3, 4)
x = torch.randn(3, 4)  # Normal distribution

# GPU
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
x = x.to(device)

# From NumPy (shares memory!)
import numpy as np
np_array = np.array([1, 2, 3])
tensor = torch.from_numpy(np_array)
```

### Autograd
```python
# Enable gradient tracking
x = torch.tensor([2.0], requires_grad=True)
y = x ** 2 + 3 * x + 1

# Compute gradients
y.backward()
print(x.grad)  # dy/dx = 2x + 3 = 7

# In training loop
optimizer.zero_grad()  # Clear gradients
loss.backward()        # Compute gradients
optimizer.step()       # Update weights
```

### Neural Network
```python
import torch.nn as nn

class SimpleNet(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super().__init__()
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(hidden_dim, output_dim)
    
    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)
        return x

model = SimpleNet(784, 256, 10)
```

### Training Loop
```python
model = SimpleNet(784, 256, 10)
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
criterion = nn.CrossEntropyLoss()

for epoch in range(num_epochs):
    model.train()
    for batch_x, batch_y in dataloader:
        # Forward
        outputs = model(batch_x)
        loss = criterion(outputs, batch_y)
        
        # Backward
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
    
    # Evaluation
    model.eval()
    with torch.no_grad():
        val_loss = evaluate(model, val_loader)
```

---

## 📐 Key Concepts

### Activation Functions
```python
nn.ReLU()      # max(0, x) - most common
nn.Sigmoid()   # 1/(1+e^-x) - output 0-1
nn.Tanh()      # output -1 to 1
nn.GELU()      # used in transformers
nn.Softmax()   # multi-class probabilities
```

### Normalization
```python
nn.BatchNorm1d(features)  # Normalize across batch (CNNs)
nn.LayerNorm(features)    # Normalize across features (Transformers)
```

### Dropout
```python
nn.Dropout(p=0.1)  # Randomly zero 10% of inputs

# Remember:
model.train()  # Dropout active
model.eval()   # Dropout disabled
```

### Loss Functions
```python
nn.MSELoss()           # Regression
nn.CrossEntropyLoss()  # Classification (includes softmax)
nn.BCELoss()           # Binary classification
```

---

## 🎯 Transformers Components

### Multi-Head Attention
```python
nn.MultiheadAttention(
    embed_dim=512,
    num_heads=8,
    dropout=0.1
)

# Usage
attn_output, attn_weights = attention(query, key, value)
```

### Transformer Encoder Layer
```python
encoder_layer = nn.TransformerEncoderLayer(
    d_model=512,
    nhead=8,
    dim_feedforward=2048,
    dropout=0.1
)
```

### Positional Encoding
```python
class PositionalEncoding(nn.Module):
    def __init__(self, d_model, max_len=5000):
        super().__init__()
        pe = torch.zeros(max_len, d_model)
        position = torch.arange(0, max_len).unsqueeze(1)
        div_term = torch.exp(torch.arange(0, d_model, 2) * 
                            (-np.log(10000.0) / d_model))
        pe[:, 0::2] = torch.sin(position * div_term)
        pe[:, 1::2] = torch.cos(position * div_term)
        self.register_buffer('pe', pe)
    
    def forward(self, x):
        return x + self.pe[:x.size(0)]
```

---

## 💻 Implement From Scratch

### Softmax
```python
def softmax(x, dim=-1):
    x_max = x.max(dim=dim, keepdim=True).values
    exp_x = torch.exp(x - x_max)  # Numerical stability
    return exp_x / exp_x.sum(dim=dim, keepdim=True)
```

### Cross-Entropy Loss
```python
def cross_entropy(predictions, targets):
    # predictions: (batch, classes) - logits
    # targets: (batch,) - class indices
    log_probs = F.log_softmax(predictions, dim=-1)
    return -log_probs[range(len(targets)), targets].mean()
```

### Scaled Dot-Product Attention
```python
def attention(Q, K, V, mask=None):
    """
    Q, K, V: (batch, seq_len, d_k)
    """
    d_k = Q.size(-1)
    
    # QK^T / sqrt(d_k)
    scores = torch.matmul(Q, K.transpose(-2, -1)) / np.sqrt(d_k)
    
    if mask is not None:
        scores = scores.masked_fill(mask == 0, -1e9)
    
    # Softmax
    attn_weights = F.softmax(scores, dim=-1)
    
    # Weighted sum of values
    output = torch.matmul(attn_weights, V)
    
    return output, attn_weights
```

---

## ❓ Top Interview Questions

### Q1: What is backpropagation?
**Answer:** Algorithm to compute gradients using chain rule. Forward pass computes output, backward pass computes gradients from loss back to weights.

### Q2: Explain vanishing/exploding gradients
**Answer:** 
- Vanishing: Gradients become very small, early layers don't learn. Cause: sigmoid/tanh, deep networks.
- Exploding: Gradients become very large, unstable training. 
- Solutions: ReLU, residual connections, gradient clipping, proper initialization.

### Q3: BatchNorm vs LayerNorm?
```
BatchNorm:
- Normalizes across batch dimension
- Used in CNNs, vision
- Depends on batch size

LayerNorm:
- Normalizes across feature dimension
- Used in Transformers/LLMs
- Independent of batch size
```

### Q4: What is dropout?
**Answer:** Regularization technique that randomly zeros neurons during training. Prevents overfitting by forcing network to not rely on specific neurons.

### Q5: model.train() vs model.eval()?
```python
model.train()  # Dropout active, BatchNorm uses batch stats
model.eval()   # Dropout off, BatchNorm uses running stats

# Always use with torch.no_grad() for inference
model.eval()
with torch.no_grad():
    output = model(input)
```

### Q6: What is attention mechanism?
**Answer:** Allows model to focus on relevant parts of input. Computes weighted sum of values based on query-key similarity.

```
Attention(Q, K, V) = softmax(QK^T / √d_k) × V
```

### Q7: Why divide by √d_k in attention?
**Answer:** As d_k grows large, dot products grow large, pushing softmax into regions with tiny gradients. Scaling by √d_k keeps the variance consistent.

### Q8: What is gradient accumulation?
```python
# Simulate larger batch when GPU memory limited
accumulation_steps = 4

for i, batch in enumerate(dataloader):
    loss = model(batch) / accumulation_steps
    loss.backward()  # Accumulate gradients
    
    if (i + 1) % accumulation_steps == 0:
        optimizer.step()
        optimizer.zero_grad()
```

---

## 🔧 Best Practices

### Weight Initialization
```python
def init_weights(m):
    if isinstance(m, nn.Linear):
        nn.init.xavier_uniform_(m.weight)
        if m.bias is not None:
            nn.init.zeros_(m.bias)

model.apply(init_weights)
```

### Learning Rate Scheduler
```python
scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(
    optimizer, T_max=100
)

for epoch in range(100):
    train(...)
    scheduler.step()
```

### Mixed Precision Training
```python
from torch.cuda.amp import autocast, GradScaler

scaler = GradScaler()

for batch in dataloader:
    with autocast():
        output = model(batch)
        loss = criterion(output, target)
    
    scaler.scale(loss).backward()
    scaler.step(optimizer)
    scaler.update()
    optimizer.zero_grad()
```

### Gradient Clipping
```python
torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
```

---

## ✅ Checklist

- [ ] Create and manipulate tensors
- [ ] Understand autograd
- [ ] Build nn.Module classes
- [ ] Implement training loop
- [ ] Know activation functions
- [ ] Understand BatchNorm vs LayerNorm
- [ ] Implement attention from scratch
- [ ] Use mixed precision training
