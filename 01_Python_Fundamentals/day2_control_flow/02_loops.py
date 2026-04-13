"""
Day 2: Loops
=============
for loops, while loops, and iteration patterns.
"""

# =============================================================================
# FOR LOOP BASICS
# =============================================================================

# Iterate over a list
models = ["gpt-4", "claude-3", "gemini"]

print("=== Basic For Loop ===")
for model in models:
    print(f"Testing {model}")


# Iterate over a string
print("\n=== Iterate String ===")
for char in "AI":
    print(char)


# Iterate with index using enumerate()
print("\n=== Enumerate (with index) ===")
for index, model in enumerate(models):
    print(f"{index}: {model}")

# Start index from 1
print("\n=== Enumerate (start=1) ===")
for index, model in enumerate(models, start=1):
    print(f"{index}. {model}")


# =============================================================================
# RANGE FUNCTION
# =============================================================================

print("\n=== Range Examples ===")

# range(stop) - 0 to stop-1
print("range(5):", list(range(5)))  # [0, 1, 2, 3, 4]

# range(start, stop)
print("range(2, 6):", list(range(2, 6)))  # [2, 3, 4, 5]

# range(start, stop, step)
print("range(0, 10, 2):", list(range(0, 10, 2)))  # [0, 2, 4, 6, 8]

# Countdown (negative step)
print("range(5, 0, -1):", list(range(5, 0, -1)))  # [5, 4, 3, 2, 1]

# Training epochs pattern
print("\n=== Training Epochs ===")
for epoch in range(1, 4):
    print(f"Epoch {epoch}/3 - Training...")


# =============================================================================
# ITERATING OVER DICTIONARIES
# =============================================================================

config = {
    "model": "gpt-4",
    "temperature": 0.7,
    "max_tokens": 100
}

print("\n=== Dictionary Iteration ===")

# Keys only (default)
print("Keys:")
for key in config:
    print(f"  {key}")

# Values only
print("Values:")
for value in config.values():
    print(f"  {value}")

# Key-value pairs
print("Items:")
for key, value in config.items():
    print(f"  {key}: {value}")


# =============================================================================
# ZIP - ITERATE MULTIPLE SEQUENCES
# =============================================================================

print("\n=== Zip Examples ===")

names = ["Model A", "Model B", "Model C"]
accuracies = [0.92, 0.88, 0.95]
losses = [0.15, 0.22, 0.10]

# Zip two lists
for name, acc in zip(names, accuracies):
    print(f"{name}: accuracy={acc}")

# Zip three lists
print("\nAll metrics:")
for name, acc, loss in zip(names, accuracies, losses):
    print(f"{name}: accuracy={acc:.2f}, loss={loss:.2f}")


# =============================================================================
# WHILE LOOP
# =============================================================================

print("\n=== While Loop ===")

count = 0
while count < 5:
    print(f"Count: {count}")
    count += 1


# Training until convergence pattern
print("\n=== Training Until Convergence ===")
import random
random.seed(42)

loss = 1.0
epoch = 0
target_loss = 0.2

while loss > target_loss and epoch < 20:
    epoch += 1
    loss *= random.uniform(0.7, 0.9)  # Decrease loss
    print(f"Epoch {epoch:2d}: loss = {loss:.4f}")

if loss <= target_loss:
    print(f"✓ Converged at epoch {epoch}!")
else:
    print(f"✗ Max epochs reached")


# =============================================================================
# BREAK AND CONTINUE
# =============================================================================

print("\n=== Break Example ===")
# Break exits the loop entirely
for i in range(10):
    if i == 5:
        print("Breaking at 5!")
        break
    print(i)

print("\n=== Continue Example ===")
# Continue skips current iteration
for i in range(5):
    if i == 2:
        print("Skipping 2...")
        continue
    print(i)


# =============================================================================
# FOR-ELSE (Unique to Python!)
# =============================================================================

print("\n=== For-Else ===")

# else runs if loop completes WITHOUT break
search_term = "gpt-5"
models = ["gpt-4", "claude-3", "gemini"]

for model in models:
    if model == search_term:
        print(f"Found {search_term}!")
        break
else:
    # This runs if break was NOT executed
    print(f"{search_term} not found in list")


# =============================================================================
# NESTED LOOPS
# =============================================================================

print("\n=== Nested Loops (Grid Search) ===")

learning_rates = [0.001, 0.01, 0.1]
batch_sizes = [16, 32]

for lr in learning_rates:
    for bs in batch_sizes:
        print(f"lr={lr}, batch_size={bs}")


# Matrix iteration
print("\n=== Matrix Iteration ===")
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for i, row in enumerate(matrix):
    for j, val in enumerate(row):
        print(f"matrix[{i}][{j}] = {val}")


# =============================================================================
# LOOP PATTERNS FOR ML
# =============================================================================

print("\n=== Mini-Batch Processing ===")

data = list(range(10))  # [0, 1, 2, ..., 9]
batch_size = 3

for i in range(0, len(data), batch_size):
    batch = data[i:i + batch_size]
    print(f"Processing batch: {batch}")


# =============================================================================
# PRACTICE EXERCISES
# =============================================================================

print("\n=== Practice: Find Best Model ===")

models_results = [
    {"name": "Model A", "accuracy": 0.92, "loss": 0.15},
    {"name": "Model B", "accuracy": 0.88, "loss": 0.22},
    {"name": "Model C", "accuracy": 0.95, "loss": 0.10},
    {"name": "Model D", "accuracy": 0.90, "loss": 0.18},
]

# Find the best model (highest accuracy)
best_model = None
best_accuracy = 0

for model in models_results:
    if model["accuracy"] > best_accuracy:
        best_accuracy = model["accuracy"]
        best_model = model["name"]

print(f"Best model: {best_model} (accuracy: {best_accuracy})")


# Using max with key function (more Pythonic)
best = max(models_results, key=lambda x: x["accuracy"])
print(f"Best model (using max): {best['name']} (accuracy: {best['accuracy']})")
