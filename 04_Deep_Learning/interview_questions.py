"""
Deep Learning & Neural Networks - Interview Questions & Answers
================================================================

35+ questions covering neural networks, training, and architectures.
"""

DL_INTERVIEW_QA = """
================================================================================
NEURAL NETWORKS BASICS - Interview Questions
================================================================================

Q1: What is a neural network?
--------------------------------------------------------------------------------
A: A neural network is a computational model inspired by the brain.

   Structure:
   - Input layer: Receives data
   - Hidden layers: Learn features
   - Output layer: Produces prediction
   
   Each layer: output = activation(weights × input + bias)
   
   Key insight: Deep networks learn hierarchical features.
   - Layer 1: Simple patterns
   - Layer 2: Combinations of patterns
   - Layer N: Complex concepts

================================================================================

Q2: What is a perceptron?
--------------------------------------------------------------------------------
A: The simplest neural network - a single artificial neuron.

   Computation:
   1. Weighted sum: z = Σ(wᵢxᵢ) + b
   2. Activation: output = activation(z)
   
   ```
        x₁ ──(w₁)──┐
        x₂ ──(w₂)──┼──> Σ ──> activation ──> output
        x₃ ──(w₃)──┘
             + bias
   ```

   Limitation: Can only learn linearly separable patterns.
   Solution: Multi-layer perceptrons (MLPs).

================================================================================

Q3: Why do we need activation functions?
--------------------------------------------------------------------------------
A: Without activation, network is just a linear transformation.

   Linear stack: y = W₂(W₁x + b₁) + b₂ = W_combined × x + b_combined
   
   No matter how deep, still linear!
   
   Activation adds non-linearity → can learn complex patterns.

   Common activations:
   - ReLU: max(0, x) - most popular for hidden layers
   - Sigmoid: 1/(1+e^(-x)) - for binary output
   - Tanh: (e^x - e^(-x))/(e^x + e^(-x)) - zero-centered
   - Softmax: e^xi / Σe^xj - multi-class output

================================================================================

Q4: Explain ReLU and its variants.
--------------------------------------------------------------------------------
A: ReLU (Rectified Linear Unit): f(x) = max(0, x)

   Advantages:
   - Simple and fast
   - No vanishing gradient for positive values
   - Sparse activation
   
   Disadvantages:
   - "Dying ReLU": Neurons stuck at 0
   - Not zero-centered
   
   Variants:
   - Leaky ReLU: f(x) = x if x > 0 else αx (α = 0.01)
   - PReLU: Same but α is learnable
   - ELU: f(x) = x if x > 0 else α(e^x - 1)
   - GELU: x × Φ(x) - used in transformers
   - Swish: x × sigmoid(x) - used in EfficientNet

================================================================================

Q5: What is forward propagation?
--------------------------------------------------------------------------------
A: Computing output from input, layer by layer.

   ```
   Input → Layer 1 → Layer 2 → ... → Output
   
   For each layer:
   z = W × x + b        # Linear transformation
   a = activation(z)    # Non-linear activation
   ```

   Example with numbers:
   ```python
   # Input: [1, 2]
   # Layer 1: W1 = [[0.1, 0.2], [0.3, 0.4]], b1 = [0, 0]
   
   z1 = [1, 2] @ [[0.1, 0.3], [0.2, 0.4]] + [0, 0]
      = [0.5, 1.1]
   
   a1 = ReLU(z1) = [0.5, 1.1]
   
   # Continue to output layer...
   ```

================================================================================

Q6: What is backpropagation?
--------------------------------------------------------------------------------
A: Algorithm to compute gradients for weight updates.

   Process:
   1. Forward pass: Compute predictions
   2. Compute loss: Compare with targets
   3. Backward pass: Compute gradients using chain rule
   4. Update weights: w = w - lr × gradient
   
   Chain rule:
   ∂Loss/∂w = ∂Loss/∂output × ∂output/∂z × ∂z/∂w
   
   Why it works:
   - Gradients flow backward through network
   - Each layer passes gradients to previous layer
   - Efficient: One forward + one backward pass

================================================================================

Q7: What is vanishing/exploding gradient problem?
--------------------------------------------------------------------------------
A: 
   VANISHING GRADIENTS:
   - Gradients become very small in early layers
   - Weights don't update (learning stops)
   - Caused by: Sigmoid/tanh activations, deep networks
   
   EXPLODING GRADIENTS:
   - Gradients become very large
   - Weights become unstable (NaN)
   - Caused by: Poor initialization, deep networks
   
   Solutions:
   - Use ReLU activation
   - Batch normalization
   - Residual connections (skip connections)
   - Proper weight initialization (Xavier, He)
   - Gradient clipping (for exploding)
   - LSTM/GRU for RNNs

================================================================================

Q8: Explain different weight initialization methods.
--------------------------------------------------------------------------------
A: 
   XAVIER (Glorot) INITIALIZATION:
   - For sigmoid/tanh activations
   - var(w) = 2 / (n_in + n_out)
   
   HE INITIALIZATION:
   - For ReLU activations
   - var(w) = 2 / n_in
   
   Why it matters:
   - Too small: Vanishing gradients
   - Too large: Exploding gradients
   
   ```python
   # Xavier
   w = np.random.randn(n_in, n_out) * np.sqrt(2.0 / (n_in + n_out))
   
   # He (Kaiming)
   w = np.random.randn(n_in, n_out) * np.sqrt(2.0 / n_in)
   ```

================================================================================

Q9: What is the difference between batch, mini-batch, and stochastic GD?
--------------------------------------------------------------------------------
A: 
   BATCH GRADIENT DESCENT:
   - Use entire dataset for each update
   - Stable but slow
   - May get stuck in local minima
   
   STOCHASTIC GRADIENT DESCENT (SGD):
   - Use single sample for each update
   - Fast but noisy
   - Good for escaping local minima
   
   MINI-BATCH GRADIENT DESCENT:
   - Use small batch (32, 64, 128, ...)
   - Balance between batch and stochastic
   - Most commonly used
   - Efficient on GPUs (parallel processing)

================================================================================

Q10: What are common optimizers and how do they work?
--------------------------------------------------------------------------------
A: 
   SGD (with momentum):
   - v = β×v + gradient
   - w = w - lr×v
   - Momentum helps escape local minima
   
   ADAM (Adaptive Moment Estimation):
   - Combines momentum + adaptive learning rates
   - Most popular optimizer
   - Works well out of the box
   
   RMSprop:
   - Adaptive learning rates
   - Good for RNNs
   
   AdamW:
   - Adam with proper weight decay
   - Used in transformers
   
   ```python
   # PyTorch
   optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
   optimizer = torch.optim.SGD(model.parameters(), lr=0.01, momentum=0.9)
   ```

================================================================================

Q11: What is a loss function? Name common ones.
--------------------------------------------------------------------------------
A: Loss measures how wrong predictions are.

   REGRESSION:
   - MSE: Mean Squared Error = mean((y - ŷ)²)
   - MAE: Mean Absolute Error = mean(|y - ŷ|)
   - Huber: Combines MSE and MAE
   
   CLASSIFICATION:
   - Cross-Entropy: -Σ y_i × log(ŷ_i)
   - Binary CE: -[y×log(ŷ) + (1-y)×log(1-ŷ)]
   - Hinge Loss: For SVM
   - Focal Loss: For imbalanced classification
   
   ```python
   # PyTorch
   criterion = nn.CrossEntropyLoss()
   criterion = nn.MSELoss()
   criterion = nn.BCEWithLogitsLoss()
   ```

================================================================================

Q12: What is the training loop in PyTorch?
--------------------------------------------------------------------------------
A: 
   ```python
   for epoch in range(num_epochs):
       for batch_x, batch_y in dataloader:
           # Forward pass
           predictions = model(batch_x)
           loss = criterion(predictions, batch_y)
           
           # Backward pass
           optimizer.zero_grad()  # Clear old gradients
           loss.backward()        # Compute gradients
           optimizer.step()       # Update weights
   
   # Evaluation
   model.eval()
   with torch.no_grad():
       predictions = model(test_x)
   ```

================================================================================

Q13: What is the difference between model.train() and model.eval()?
--------------------------------------------------------------------------------
A: 
   model.train():
   - Enables training behavior
   - Dropout is active
   - BatchNorm uses batch statistics
   
   model.eval():
   - Disables training behavior
   - Dropout is disabled
   - BatchNorm uses running statistics
   
   ```python
   model.train()  # Before training
   for batch in train_loader:
       ...
   
   model.eval()   # Before evaluation
   with torch.no_grad():  # No gradient computation
       predictions = model(test_data)
   ```

================================================================================

Q14: What is torch.no_grad() and why use it?
--------------------------------------------------------------------------------
A: Disables gradient computation.

   Benefits:
   - Faster computation
   - Less memory usage
   - Required during inference
   
   ```python
   # During evaluation
   with torch.no_grad():
       outputs = model(inputs)
   
   # During inference
   model.eval()
   with torch.no_grad():
       predictions = model(new_data)
   ```

================================================================================

Q15: What is a CNN and how does it work?
--------------------------------------------------------------------------------
A: Convolutional Neural Network - designed for images.

   Key components:
   1. CONVOLUTIONAL LAYER:
      - Applies filters to detect features
      - Preserves spatial relationships
      - Fewer parameters than fully connected
   
   2. POOLING LAYER:
      - Reduces spatial size
      - Max pooling or average pooling
      - Makes features translation invariant
   
   3. FULLY CONNECTED LAYER:
      - Final classification
      - After flattening conv features
   
   Architecture: Conv → ReLU → Pool → Conv → ReLU → Pool → FC → Softmax

================================================================================

Q16: What is a kernel/filter in CNN?
--------------------------------------------------------------------------------
A: Small matrix that slides over input to detect features.

   Example 3×3 edge detection filter:
   ```
   [-1, -1, -1]
   [-1,  8, -1]
   [-1, -1, -1]
   ```

   Operation:
   - Slide filter over input
   - Element-wise multiply and sum
   - Produces feature map
   
   ```
   Input:       Filter:      Output:
   [1 2 3 4]    [1 0]        [?]
   [5 6 7 8]    [0 1]
   ```

================================================================================

Q17: What is padding and stride in CNN?
--------------------------------------------------------------------------------
A: 
   PADDING: Add zeros around input
   - 'valid': No padding, output smaller
   - 'same': Pad to keep same size
   
   STRIDE: Step size when sliding filter
   - Stride 1: Move 1 pixel at a time
   - Stride 2: Move 2 pixels, output halved
   
   Output size formula:
   output = (input + 2×padding - filter) / stride + 1
   
   Example:
   - Input: 32×32
   - Filter: 3×3
   - Padding: 1
   - Stride: 1
   - Output: (32 + 2 - 3) / 1 + 1 = 32×32

================================================================================

Q18: What is an RNN and why is it used?
--------------------------------------------------------------------------------
A: Recurrent Neural Network - for sequential data.

   Key feature: Hidden state carries information across time steps.
   
   h_t = activation(W_hh × h_{t-1} + W_xh × x_t + b)
   y_t = W_hy × h_t + b_y
   
   Use cases:
   - Time series
   - Natural language
   - Speech
   
   Problems:
   - Vanishing gradients for long sequences
   - Solution: LSTM, GRU

================================================================================

Q19: What is LSTM and how does it solve RNN problems?
--------------------------------------------------------------------------------
A: Long Short-Term Memory - RNN with gating mechanisms.

   Gates:
   - Forget gate: What to remove from memory
   - Input gate: What to add to memory
   - Output gate: What to output
   
   Cell state: Carries long-term memory
   Hidden state: Short-term output
   
   Advantage:
   - Can learn long-range dependencies
   - Gates control information flow
   - Mitigates vanishing gradient

================================================================================

Q20: What is transfer learning?
--------------------------------------------------------------------------------
A: Using a pre-trained model for a new task.

   Approaches:
   1. FEATURE EXTRACTION:
      - Freeze pre-trained layers
      - Only train new classifier
   
   2. FINE-TUNING:
      - Start with pre-trained weights
      - Train all layers (lower learning rate)
   
   ```python
   # Load pre-trained model
   model = torchvision.models.resnet50(pretrained=True)
   
   # Freeze layers
   for param in model.parameters():
       param.requires_grad = False
   
   # Replace classifier
   model.fc = nn.Linear(2048, num_classes)
   ```

   Why it works:
   - Lower layers learn general features
   - Less data needed for new task
   - Faster training

================================================================================

Q21: What is dropout and how does it work?
--------------------------------------------------------------------------------
A: Regularization by randomly zeroing neurons during training.

   ```python
   # Training: Randomly zero with probability p
   # Scale remaining by 1/(1-p)
   
   nn.Dropout(p=0.5)  # 50% dropout
   ```

   Why it works:
   - Prevents co-adaptation
   - Like training ensemble of networks
   - Forces redundancy
   
   During inference: Dropout disabled, use all neurons.

================================================================================

Q22: What is batch normalization and why is it useful?
--------------------------------------------------------------------------------
A: Normalizes layer inputs to have mean=0, std=1.

   Process:
   1. μ = mean of batch
   2. σ² = variance of batch
   3. x̂ = (x - μ) / √(σ² + ε)
   4. y = γx̂ + β (learnable scale and shift)
   
   Benefits:
   - Faster training
   - Higher learning rates
   - Regularization effect
   - Reduces internal covariate shift
   
   Alternatives:
   - Layer Norm (used in Transformers)
   - Group Norm
   - Instance Norm (style transfer)

================================================================================

Q23: What are residual connections (skip connections)?
--------------------------------------------------------------------------------
A: Connections that skip layers, allowing gradient flow.

   ```
   Input ──────────────────────────┐
     │                              │
     └──→ Layer → Layer → Layer ───┼──→ Add → Output
                                    │
   ```

   output = F(x) + x  (where F is the residual function)
   
   Benefits:
   - Gradients flow directly (no vanishing)
   - Can train very deep networks (100+ layers)
   - Easier to learn identity mapping
   
   Used in:
   - ResNet
   - Transformers
   - DenseNet (dense connections)

================================================================================

Q24: How do you decide the architecture of a neural network?
--------------------------------------------------------------------------------
A: Consider:

   DEPTH (number of layers):
   - More depth = more capacity
   - Too deep = overfitting, hard to train
   - Start simple, increase if underfitting
   
   WIDTH (neurons per layer):
   - Wider = more features
   - Balance with depth
   
   ARCHITECTURE TYPE:
   - Tabular data: MLP
   - Images: CNN
   - Sequences: RNN/LSTM/Transformer
   
   HYPERPARAMETERS:
   - Learning rate: Most important
   - Batch size: 32-256 common
   - Regularization: Dropout, weight decay
   
   Best practice: Start with proven architectures.

================================================================================

Q25: What is the difference between parameters and hyperparameters?
--------------------------------------------------------------------------------
A: 
   PARAMETERS:
   - Learned from data
   - Weights and biases
   - Updated during training
   
   HYPERPARAMETERS:
   - Set before training
   - Learning rate, batch size, architecture
   - Tuned via validation performance
   
   ```python
   # Hyperparameters
   learning_rate = 0.001
   batch_size = 32
   num_layers = 3
   
   # Parameters (learned)
   model = nn.Linear(10, 5)  # Contains weights and biases
   ```

================================================================================

Q26: What is learning rate scheduling?
--------------------------------------------------------------------------------
A: Adjusting learning rate during training.

   Strategies:
   - Step decay: Reduce by factor every N epochs
   - Exponential decay: lr = lr₀ × e^(-kt)
   - Cosine annealing: Smooth decrease
   - Warmup: Start low, increase, then decrease
   - Reduce on plateau: Reduce when loss stagnates
   
   ```python
   # PyTorch schedulers
   scheduler = torch.optim.lr_scheduler.StepLR(optimizer, step_size=30, gamma=0.1)
   scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=100)
   scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(optimizer, patience=10)
   
   # Use in training loop
   for epoch in range(epochs):
       train(...)
       scheduler.step()
   ```

================================================================================

Q27: What is early stopping?
--------------------------------------------------------------------------------
A: Stop training when validation loss stops improving.

   ```python
   best_loss = float('inf')
   patience = 10
   counter = 0
   
   for epoch in range(epochs):
       train(...)
       val_loss = validate(...)
       
       if val_loss < best_loss:
           best_loss = val_loss
           save_model()
           counter = 0
       else:
           counter += 1
           if counter >= patience:
               print("Early stopping!")
               break
   ```

   Benefits:
   - Prevents overfitting
   - Saves training time
   - Acts as regularization

================================================================================

Q28: How do you debug a neural network that isn't learning?
--------------------------------------------------------------------------------
A: 
   1. CHECK DATA:
      - Data loaded correctly?
      - Labels correct?
      - Data normalized?
   
   2. CHECK LOSS:
      - Loss decreasing?
      - Loss exploding/NaN?
   
   3. OVERFIT ONE BATCH:
      - Can model memorize small batch?
      - If not, bug in model/training
   
   4. CHECK GRADIENTS:
      - Are gradients flowing?
      - Gradient magnitudes reasonable?
   
   5. SIMPLIFY:
      - Try smaller model
      - Try simpler dataset
   
   6. HYPERPARAMETERS:
      - Learning rate too high/low?
      - Batch size appropriate?
   
   ```python
   # Debug: Check if model can overfit one batch
   batch_x, batch_y = next(iter(train_loader))
   for i in range(1000):
       loss = train_step(batch_x, batch_y)
       if i % 100 == 0:
           print(f"Step {i}: Loss = {loss}")
   # Loss should go to ~0 if model is working
   ```

================================================================================

Q29: What is data augmentation?
--------------------------------------------------------------------------------
A: Artificially increasing training data by applying transformations.

   For images:
   - Rotation
   - Flipping
   - Scaling
   - Cropping
   - Color jittering
   - Cutout/CutMix
   
   For text:
   - Synonym replacement
   - Back-translation
   - Random deletion/insertion
   
   Benefits:
   - More training data
   - Regularization
   - Better generalization
   
   ```python
   transform = transforms.Compose([
       transforms.RandomHorizontalFlip(),
       transforms.RandomRotation(10),
       transforms.ColorJitter(brightness=0.2),
       transforms.ToTensor(),
   ])
   ```

================================================================================

Q30: What is mixed precision training?
--------------------------------------------------------------------------------
A: Using both FP16 and FP32 during training.

   Benefits:
   - Faster training (2-3x)
   - Less memory (fit larger batches)
   - Same accuracy
   
   How it works:
   - Forward/backward in FP16 (faster)
   - Weights stored in FP32 (accuracy)
   - Loss scaling to prevent underflow
   
   ```python
   # PyTorch automatic mixed precision
   scaler = torch.cuda.amp.GradScaler()
   
   for data, target in loader:
       with torch.cuda.amp.autocast():
           output = model(data)
           loss = criterion(output, target)
       
       scaler.scale(loss).backward()
       scaler.step(optimizer)
       scaler.update()
   ```

================================================================================
"""

def print_qa():
    print(DL_INTERVIEW_QA)

if __name__ == "__main__":
    print("Deep Learning Interview Questions - 30 Q&A")
    print("Run print_qa() to see all questions")
