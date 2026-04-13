"""
Day 4: Dictionaries
====================
Key-value pairs - essential for configurations, data, and ML.
"""

# =============================================================================
# CREATING DICTIONARIES
# =============================================================================

# Empty dictionary
empty = {}
empty2 = dict()

# With initial values
model_config = {
    "name": "gpt-4",
    "temperature": 0.7,
    "max_tokens": 100
}

# From list of tuples
pairs = [("a", 1), ("b", 2), ("c", 3)]
from_pairs = dict(pairs)

# Using dict() constructor
using_constructor = dict(name="gpt-4", version=4, active=True)

# Dictionary comprehension
squares = {x: x**2 for x in range(5)}

print("=== Creating Dictionaries ===")
print(f"model_config: {model_config}")
print(f"from_pairs: {from_pairs}")
print(f"squares: {squares}")


# =============================================================================
# ACCESSING VALUES
# =============================================================================

print("\n=== Accessing Values ===")

config = {"model": "gpt-4", "temperature": 0.7, "max_tokens": 100}

# Using key (raises KeyError if not found)
print(f"config['model'] = {config['model']}")

# Using get() (returns None or default if not found)
print(f"config.get('model') = {config.get('model')}")
print(f"config.get('stream') = {config.get('stream')}")  # None
print(f"config.get('stream', False) = {config.get('stream', False)}")  # Default

# Check if key exists
print(f"'model' in config: {'model' in config}")
print(f"'stream' in config: {'stream' in config}")


# =============================================================================
# MODIFYING DICTIONARIES
# =============================================================================

print("\n=== Modifying Dictionaries ===")

config = {"model": "gpt-3.5", "temperature": 0.7}
print(f"Original: {config}")

# Add or update key
config["model"] = "gpt-4"
config["max_tokens"] = 100
print(f"After update: {config}")

# Update multiple keys at once
config.update({"temperature": 0.5, "stream": True})
print(f"After bulk update: {config}")

# Remove key
del config["stream"]
print(f"After del 'stream': {config}")

# Remove and return value
temp = config.pop("temperature")
print(f"After pop('temperature'): {config}, popped: {temp}")

# Remove with default (no error if missing)
missing = config.pop("nonexistent", "default_value")
print(f"pop with default: {missing}")

# setdefault - get value or set if not exists
config.setdefault("temperature", 1.0)  # Sets because not exists
config.setdefault("model", "gpt-3")    # Doesn't change (exists)
print(f"After setdefault: {config}")


# =============================================================================
# ITERATING
# =============================================================================

print("\n=== Iterating ===")

config = {"model": "gpt-4", "temperature": 0.7, "max_tokens": 100}

# Keys (default)
print("Keys:")
for key in config:
    print(f"  {key}")

# Values
print("Values:")
for value in config.values():
    print(f"  {value}")

# Key-value pairs
print("Items:")
for key, value in config.items():
    print(f"  {key}: {value}")


# =============================================================================
# DICTIONARY METHODS
# =============================================================================

print("\n=== Dictionary Methods ===")

config = {"model": "gpt-4", "temperature": 0.7}

print(f"keys(): {list(config.keys())}")
print(f"values(): {list(config.values())}")
print(f"items(): {list(config.items())}")

# Copy
copy_config = config.copy()
copy_config["model"] = "claude"
print(f"Original after copy modified: {config}")  # Unchanged

# Clear
clear_copy = config.copy()
clear_copy.clear()
print(f"After clear(): {clear_copy}")


# =============================================================================
# NESTED DICTIONARIES
# =============================================================================

print("\n=== Nested Dictionaries ===")

models = {
    "gpt-4": {
        "provider": "OpenAI",
        "parameters": 1_700_000_000_000,
        "pricing": {"input": 0.03, "output": 0.06}
    },
    "claude-3": {
        "provider": "Anthropic",
        "parameters": None,
        "pricing": {"input": 0.015, "output": 0.075}
    }
}

# Access nested values
print(f"GPT-4 provider: {models['gpt-4']['provider']}")
print(f"GPT-4 input price: ${models['gpt-4']['pricing']['input']}")

# Safe nested access
def safe_get(d, *keys, default=None):
    """Safely get nested dictionary values."""
    for key in keys:
        if isinstance(d, dict):
            d = d.get(key, default)
        else:
            return default
    return d

print(f"Safe access: {safe_get(models, 'gpt-4', 'pricing', 'input')}")
print(f"Missing key: {safe_get(models, 'gpt-4', 'missing', 'key', default='N/A')}")


# =============================================================================
# DICTIONARY COMPREHENSION
# =============================================================================

print("\n=== Dictionary Comprehension ===")

# Basic comprehension
squares = {x: x**2 for x in range(5)}
print(f"Squares: {squares}")

# With condition
even_squares = {x: x**2 for x in range(10) if x % 2 == 0}
print(f"Even squares: {even_squares}")

# From two lists
keys = ["a", "b", "c"]
values = [1, 2, 3]
combined = {k: v for k, v in zip(keys, values)}
print(f"Combined: {combined}")

# Transform dictionary
original = {"a": 1, "b": 2, "c": 3}
doubled = {k: v * 2 for k, v in original.items()}
print(f"Doubled values: {doubled}")

# Filter dictionary
scores = {"Alice": 95, "Bob": 78, "Charlie": 88, "David": 92}
passing = {name: score for name, score in scores.items() if score >= 80}
print(f"Passing: {passing}")


# =============================================================================
# COMMON PATTERNS
# =============================================================================

print("\n=== Common Patterns ===")

# Count occurrences
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
count = {}
for word in words:
    count[word] = count.get(word, 0) + 1
print(f"Word count: {count}")

# Using collections.Counter (better)
from collections import Counter
count = Counter(words)
print(f"Counter: {dict(count)}")
print(f"Most common: {count.most_common(2)}")

# Group by
students = [
    {"name": "Alice", "grade": "A"},
    {"name": "Bob", "grade": "B"},
    {"name": "Charlie", "grade": "A"},
    {"name": "David", "grade": "B"}
]

by_grade = {}
for student in students:
    grade = student["grade"]
    if grade not in by_grade:
        by_grade[grade] = []
    by_grade[grade].append(student["name"])
print(f"By grade: {by_grade}")

# Using defaultdict (better)
from collections import defaultdict
by_grade = defaultdict(list)
for student in students:
    by_grade[student["grade"]].append(student["name"])
print(f"defaultdict: {dict(by_grade)}")


# =============================================================================
# PRACTICAL: MODEL REGISTRY
# =============================================================================

print("\n=== Model Registry ===")

class ModelRegistry:
    def __init__(self):
        self._models = {}
    
    def register(self, name, model_info):
        """Register a model."""
        self._models[name] = model_info
    
    def get(self, name):
        """Get model info."""
        return self._models.get(name)
    
    def list_models(self):
        """List all model names."""
        return list(self._models.keys())
    
    def find_by_provider(self, provider):
        """Find models by provider."""
        return {name: info for name, info in self._models.items() 
                if info.get("provider") == provider}


registry = ModelRegistry()
registry.register("gpt-4", {"provider": "OpenAI", "type": "chat"})
registry.register("gpt-3.5", {"provider": "OpenAI", "type": "chat"})
registry.register("claude-3", {"provider": "Anthropic", "type": "chat"})

print(f"All models: {registry.list_models()}")
print(f"OpenAI models: {registry.find_by_provider('OpenAI')}")
