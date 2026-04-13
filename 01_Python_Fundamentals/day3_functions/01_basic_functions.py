"""
Day 3: Basic Functions
=======================
Functions are the building blocks of reusable code.
"""

# =============================================================================
# DEFINING FUNCTIONS
# =============================================================================

def greet(name):
    """
    Greet a user by name.
    
    Args:
        name: The name of the person to greet
    
    Returns:
        A greeting string
    """
    return f"Hello, {name}!"


# Calling the function
message = greet("Nitansshu")
print(message)  # Hello, Nitansshu!


# =============================================================================
# FUNCTION WITH MULTIPLE PARAMETERS
# =============================================================================

def calculate_loss(predicted, actual):
    """Calculate Mean Squared Error."""
    n = len(predicted)
    mse = sum((p - a) ** 2 for p, a in zip(predicted, actual)) / n
    return mse


predictions = [2.5, 0.0, 2.1, 7.8]
actuals = [3.0, -0.5, 2.0, 7.5]
loss = calculate_loss(predictions, actuals)
print(f"MSE Loss: {loss:.4f}")


# =============================================================================
# DEFAULT PARAMETERS
# =============================================================================

def train_model(epochs=10, learning_rate=0.001, batch_size=32):
    """Train a model with configurable hyperparameters."""
    print(f"Training for {epochs} epochs")
    print(f"Learning rate: {learning_rate}")
    print(f"Batch size: {batch_size}")
    return {"epochs": epochs, "lr": learning_rate, "bs": batch_size}


print("\n=== Default Parameters ===")
train_model()                        # Uses all defaults
train_model(epochs=20)               # Override epochs only
train_model(learning_rate=0.01)      # Override learning_rate only
train_model(epochs=50, batch_size=64) # Override multiple


# =============================================================================
# KEYWORD vs POSITIONAL ARGUMENTS
# =============================================================================

def describe_model(name, version, accuracy):
    """Describe a model."""
    return f"{name} v{version} - Accuracy: {accuracy:.2%}"


# Positional arguments (order matters)
print(describe_model("GPT", 4, 0.95))

# Keyword arguments (order doesn't matter)
print(describe_model(accuracy=0.92, name="Claude", version=3))

# Mixed (positional first, then keyword)
print(describe_model("Gemini", version=1.5, accuracy=0.90))


# =============================================================================
# MULTIPLE RETURN VALUES
# =============================================================================

def get_model_metrics(predictions, actuals):
    """Calculate multiple metrics."""
    correct = sum(p == a for p, a in zip(predictions, actuals))
    total = len(predictions)
    accuracy = correct / total
    error_rate = 1 - accuracy
    
    return accuracy, error_rate, correct, total


# Unpack all values
preds = [1, 1, 0, 1, 0]
acts = [1, 0, 0, 1, 1]

acc, err, correct, total = get_model_metrics(preds, acts)
print(f"\nAccuracy: {acc:.2%}, Errors: {err:.2%}, Correct: {correct}/{total}")

# Ignore some values with underscore
acc, _, _, _ = get_model_metrics(preds, acts)


# =============================================================================
# RETURNING DICTIONARIES (Better for many values)
# =============================================================================

def evaluate_model(predictions, actuals):
    """Evaluate model and return metrics as dictionary."""
    correct = sum(p == a for p, a in zip(predictions, actuals))
    total = len(predictions)
    
    return {
        "accuracy": correct / total,
        "error_rate": 1 - (correct / total),
        "correct": correct,
        "total": total,
        "incorrect": total - correct
    }


metrics = evaluate_model(preds, acts)
print(f"\nMetrics: {metrics}")
print(f"Accuracy: {metrics['accuracy']:.2%}")


# =============================================================================
# DOCSTRINGS (Documentation)
# =============================================================================

def softmax(logits, temperature=1.0):
    """
    Apply softmax function to convert logits to probabilities.
    
    The softmax function transforms raw scores (logits) into a 
    probability distribution that sums to 1.
    
    Args:
        logits: List of raw prediction scores
        temperature: Controls randomness (lower = more deterministic)
    
    Returns:
        List of probabilities that sum to 1
    
    Example:
        >>> softmax([2.0, 1.0, 0.1])
        [0.659, 0.242, 0.099]
    
    Raises:
        ValueError: If logits is empty
    """
    import math
    
    if not logits:
        raise ValueError("logits cannot be empty")
    
    # Scale by temperature
    scaled = [l / temperature for l in logits]
    
    # Softmax calculation
    max_val = max(scaled)
    exp_vals = [math.exp(l - max_val) for l in scaled]
    sum_exp = sum(exp_vals)
    
    return [e / sum_exp for e in exp_vals]


# Access docstring
print(f"\nDocstring:\n{softmax.__doc__}")

# Use help() to see documentation
# help(softmax)


# =============================================================================
# TYPE HINTS (Modern Python - improves code readability)
# =============================================================================

def calculate_accuracy(predictions: list[int], 
                       actuals: list[int]) -> float:
    """Calculate accuracy with type hints."""
    if len(predictions) != len(actuals):
        raise ValueError("Lists must have same length")
    
    correct: int = sum(p == a for p, a in zip(predictions, actuals))
    total: int = len(predictions)
    accuracy: float = correct / total
    
    return accuracy


# Type hints don't enforce types, but help with:
# - Code readability
# - IDE autocomplete
# - Static analysis tools (mypy)


# =============================================================================
# PRACTICE: Build a Model Configuration Function
# =============================================================================

def create_model_config(
    model_name: str,
    task: str = "chat",
    temperature: float = 0.7,
    max_tokens: int = 100,
    top_p: float = 1.0,
    stream: bool = False
) -> dict:
    """
    Create a configuration dictionary for an LLM API call.
    
    Args:
        model_name: Name of the model (e.g., 'gpt-4')
        task: Type of task ('chat', 'completion', 'embedding')
        temperature: Randomness (0-2, lower = more deterministic)
        max_tokens: Maximum tokens in response
        top_p: Nucleus sampling parameter
        stream: Whether to stream response
    
    Returns:
        Configuration dictionary
    """
    config = {
        "model": model_name,
        "task": task,
        "parameters": {
            "temperature": temperature,
            "max_tokens": max_tokens,
            "top_p": top_p
        },
        "stream": stream
    }
    
    # Validate temperature
    if not 0 <= temperature <= 2:
        raise ValueError("temperature must be between 0 and 2")
    
    return config


# Test the function
print("\n=== Model Config ===")
config = create_model_config("gpt-4", temperature=0.5, max_tokens=500)
print(config)
