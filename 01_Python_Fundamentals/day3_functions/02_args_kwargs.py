"""
Day 3: *args and **kwargs
==========================
Variable-length arguments for flexible functions.
"""

# =============================================================================
# *args - Variable Positional Arguments
# =============================================================================

def calculate_mean(*numbers):
    """
    Calculate mean of any number of arguments.
    *args collects extra positional arguments into a TUPLE.
    """
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


print("=== *args Examples ===")
print(f"mean(1, 2, 3) = {calculate_mean(1, 2, 3)}")
print(f"mean(1, 2, 3, 4, 5) = {calculate_mean(1, 2, 3, 4, 5)}")
print(f"mean(10) = {calculate_mean(10)}")
print(f"mean() = {calculate_mean()}")


def print_models(*models):
    """Print all models passed."""
    print(f"Received {len(models)} models:")
    for i, model in enumerate(models, 1):
        print(f"  {i}. {model}")


print("\n")
print_models("gpt-4", "claude-3", "gemini", "llama")


# =============================================================================
# **kwargs - Variable Keyword Arguments
# =============================================================================

def create_config(**settings):
    """
    Create a config with any keyword arguments.
    **kwargs collects extra keyword arguments into a DICTIONARY.
    """
    # Start with defaults
    config = {
        "model": "gpt-3.5-turbo",
        "temperature": 0.7,
        "max_tokens": 100
    }
    
    # Update with provided settings
    config.update(settings)
    
    return config


print("\n=== **kwargs Examples ===")
print(f"Default config: {create_config()}")
print(f"Custom temp: {create_config(temperature=0.5)}")
print(f"Full custom: {create_config(model='gpt-4', temperature=0.3, max_tokens=500)}")


def log_request(**kwargs):
    """Log all request parameters."""
    print("Request parameters:")
    for key, value in kwargs.items():
        print(f"  {key}: {value}")


print("\n")
log_request(url="/api/chat", method="POST", timeout=30, retries=3)


# =============================================================================
# COMBINING REGULAR ARGS, *args, and **kwargs
# =============================================================================

def train_model(model_name, *layers, epochs=10, **hyperparams):
    """
    Flexible training function.
    
    Args:
        model_name: Required positional argument
        *layers: Variable positional arguments (layer sizes)
        epochs: Keyword-only argument with default
        **hyperparams: Variable keyword arguments
    """
    print(f"\n=== Training {model_name} ===")
    print(f"Layers: {layers}")
    print(f"Epochs: {epochs}")
    print(f"Hyperparameters: {hyperparams}")


# Different ways to call
train_model("MyModel")
train_model("CNN", 64, 128, 256)
train_model("RNN", 128, 64, epochs=20)
train_model("Transformer", 512, 512, epochs=50, 
            learning_rate=0.001, dropout=0.1, batch_size=32)


# =============================================================================
# UNPACKING ARGUMENTS
# =============================================================================

def add(a, b, c):
    """Simple add function."""
    return a + b + c


# Unpack list/tuple into positional arguments
numbers = [1, 2, 3]
print(f"\n=== Unpacking ===")
print(f"add(*[1, 2, 3]) = {add(*numbers)}")

# Unpack dictionary into keyword arguments
params = {"a": 10, "b": 20, "c": 30}
print(f"add(**{{'a': 10, 'b': 20, 'c': 30}}) = {add(**params)}")


# Practical example: passing config to function
def call_api(model, temperature, max_tokens):
    """Simulate API call."""
    return f"Called {model} with temp={temperature}, max_tokens={max_tokens}"


config = {
    "model": "gpt-4",
    "temperature": 0.7,
    "max_tokens": 100
}

result = call_api(**config)  # Unpacks dict into keyword args
print(f"API call: {result}")


# =============================================================================
# PRACTICAL: FLEXIBLE MODEL BUILDER
# =============================================================================

def build_neural_network(input_size, output_size, *hidden_layers, 
                         activation="relu", dropout=0.0, **extra_config):
    """
    Build a neural network configuration.
    
    Args:
        input_size: Size of input layer
        output_size: Size of output layer
        *hidden_layers: Sizes of hidden layers
        activation: Activation function
        dropout: Dropout rate
        **extra_config: Additional configuration options
    
    Returns:
        Network configuration dictionary
    """
    layers = []
    
    # Input layer
    prev_size = input_size
    
    # Hidden layers
    for i, size in enumerate(hidden_layers):
        layers.append({
            "name": f"hidden_{i+1}",
            "in_features": prev_size,
            "out_features": size,
            "activation": activation,
            "dropout": dropout
        })
        prev_size = size
    
    # Output layer
    layers.append({
        "name": "output",
        "in_features": prev_size,
        "out_features": output_size,
        "activation": "softmax"
    })
    
    return {
        "layers": layers,
        "total_layers": len(layers),
        "extra_config": extra_config
    }


# Build different networks
print("\n=== Neural Network Builder ===")

# Simple network
simple_net = build_neural_network(784, 10, 128)
print(f"Simple: {simple_net['total_layers']} layers")

# Deep network with config
deep_net = build_neural_network(
    784, 10,  # input, output
    512, 256, 128, 64,  # hidden layers
    activation="leaky_relu",
    dropout=0.3,
    batch_norm=True,  # extra config
    weight_init="xavier"  # extra config
)
print(f"Deep: {deep_net['total_layers']} layers")
print(f"Extra config: {deep_net['extra_config']}")


# =============================================================================
# KEYWORD-ONLY ARGUMENTS (after *)
# =============================================================================

def process_data(data, *, normalize=False, shuffle=False):
    """
    Arguments after * must be keyword-only.
    This prevents errors from wrong argument order.
    """
    print(f"Data: {data}")
    print(f"Normalize: {normalize}, Shuffle: {shuffle}")


print("\n=== Keyword-Only Arguments ===")
process_data([1, 2, 3], normalize=True)
# process_data([1, 2, 3], True)  # ERROR! Must use keyword


# =============================================================================
# POSITIONAL-ONLY ARGUMENTS (before /)
# =============================================================================

def divide(a, b, /):
    """
    Arguments before / must be positional-only.
    Useful for functions where parameter names shouldn't matter.
    """
    return a / b


print(f"\ndivide(10, 2) = {divide(10, 2)}")
# divide(a=10, b=2)  # ERROR! Must be positional


# Combined: positional-only, regular, keyword-only
def complete_example(pos_only, /, regular, *, kw_only):
    """
    pos_only: must be positional
    regular: can be either
    kw_only: must be keyword
    """
    return f"pos={pos_only}, reg={regular}, kw={kw_only}"


print(complete_example(1, 2, kw_only=3))
print(complete_example(1, regular=2, kw_only=3))
