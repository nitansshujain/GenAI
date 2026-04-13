"""
Day 3: Lambda Functions
========================
Anonymous functions for simple operations.
"""

# =============================================================================
# BASIC LAMBDA
# =============================================================================

# Regular function
def square(x):
    return x ** 2

# Lambda equivalent
square_lambda = lambda x: x ** 2

print("=== Basic Lambda ===")
print(f"square(5) = {square(5)}")
print(f"square_lambda(5) = {square_lambda(5)}")


# Lambda with multiple arguments
add = lambda x, y: x + y
multiply = lambda x, y, z: x * y * z

print(f"add(3, 4) = {add(3, 4)}")
print(f"multiply(2, 3, 4) = {multiply(2, 3, 4)}")


# =============================================================================
# LAMBDA WITH SORTED() - Most Common Use
# =============================================================================

print("\n=== Sorting with Lambda ===")

# Sort models by accuracy
models = [
    {"name": "gpt-4", "accuracy": 0.95, "cost": 0.03},
    {"name": "gpt-3.5", "accuracy": 0.88, "cost": 0.002},
    {"name": "claude-3", "accuracy": 0.92, "cost": 0.015},
    {"name": "gemini", "accuracy": 0.90, "cost": 0.01}
]

# Sort by accuracy (descending)
by_accuracy = sorted(models, key=lambda x: x["accuracy"], reverse=True)
print("By accuracy (desc):")
for m in by_accuracy:
    print(f"  {m['name']}: {m['accuracy']}")

# Sort by cost (ascending)
by_cost = sorted(models, key=lambda x: x["cost"])
print("\nBy cost (asc):")
for m in by_cost:
    print(f"  {m['name']}: ${m['cost']}")

# Sort by multiple criteria (cost first, then accuracy)
by_cost_acc = sorted(models, key=lambda x: (x["cost"], -x["accuracy"]))


# Sort list of tuples
scores = [(95, "Alice"), (88, "Bob"), (95, "Charlie")]
# Sort by score (desc), then name (asc)
sorted_scores = sorted(scores, key=lambda x: (-x[0], x[1]))
print(f"\nSorted scores: {sorted_scores}")


# =============================================================================
# LAMBDA WITH MAP() - Apply function to all elements
# =============================================================================

print("\n=== Map with Lambda ===")

numbers = [1, 2, 3, 4, 5]

# Square all numbers
squared = list(map(lambda x: x ** 2, numbers))
print(f"Original: {numbers}")
print(f"Squared: {squared}")

# Convert temperatures
celsius = [0, 20, 30, 100]
fahrenheit = list(map(lambda c: (c * 9/5) + 32, celsius))
print(f"\nCelsius: {celsius}")
print(f"Fahrenheit: {fahrenheit}")

# Extract field from list of dicts
model_names = list(map(lambda m: m["name"], models))
print(f"\nModel names: {model_names}")


# =============================================================================
# LAMBDA WITH FILTER() - Keep elements that match condition
# =============================================================================

print("\n=== Filter with Lambda ===")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Keep only even numbers
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Original: {numbers}")
print(f"Evens: {evens}")

# Keep numbers greater than 5
greater_than_5 = list(filter(lambda x: x > 5, numbers))
print(f"Greater than 5: {greater_than_5}")

# Filter models with accuracy > 0.9
high_accuracy = list(filter(lambda m: m["accuracy"] > 0.9, models))
print(f"\nHigh accuracy models: {[m['name'] for m in high_accuracy]}")

# Combine filter and map
# Get names of models with accuracy > 0.9
names = list(map(lambda m: m["name"], 
                 filter(lambda m: m["accuracy"] > 0.9, models)))
print(f"High accuracy model names: {names}")


# =============================================================================
# LAMBDA WITH REDUCE() - Accumulate values
# =============================================================================

from functools import reduce

print("\n=== Reduce with Lambda ===")

numbers = [1, 2, 3, 4, 5]

# Sum all numbers
total = reduce(lambda acc, x: acc + x, numbers)
print(f"Sum of {numbers} = {total}")

# Find maximum
maximum = reduce(lambda acc, x: acc if acc > x else x, numbers)
print(f"Max of {numbers} = {maximum}")

# Concatenate strings
words = ["Hello", " ", "World", "!"]
sentence = reduce(lambda acc, word: acc + word, words)
print(f"Concatenated: '{sentence}'")


# =============================================================================
# LAMBDA IN DATA PROCESSING PIPELINES
# =============================================================================

print("\n=== Data Processing Pipeline ===")

# Raw data
raw_scores = ["85", "92", "78", "95", "88", "invalid", "90"]

# Pipeline: filter valid -> convert to int -> filter passing -> sort
pipeline_result = sorted(
    filter(
        lambda x: x >= 80,  # Filter passing (>= 80)
        map(
            lambda x: int(x),  # Convert to int
            filter(
                lambda x: x.isdigit(),  # Filter valid numbers
                raw_scores
            )
        )
    ),
    reverse=True  # Sort descending
)

print(f"Raw: {raw_scores}")
print(f"Processed (passing, sorted): {pipeline_result}")


# =============================================================================
# LIST COMPREHENSION VS MAP/FILTER (Preferred in Python)
# =============================================================================

print("\n=== Comprehension vs Lambda ===")

numbers = [1, 2, 3, 4, 5]

# Map equivalent
squared_map = list(map(lambda x: x**2, numbers))
squared_comp = [x**2 for x in numbers]  # More Pythonic!
print(f"Map: {squared_map}")
print(f"Comprehension: {squared_comp}")

# Filter equivalent
evens_filter = list(filter(lambda x: x % 2 == 0, numbers))
evens_comp = [x for x in numbers if x % 2 == 0]  # More Pythonic!
print(f"Filter: {evens_filter}")
print(f"Comprehension: {evens_comp}")

# Combined map + filter
combined_lambda = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, numbers)))
combined_comp = [x**2 for x in numbers if x % 2 == 0]  # More readable!
print(f"Lambda: {combined_lambda}")
print(f"Comprehension: {combined_comp}")


# =============================================================================
# PRACTICAL: SORTING ML RESULTS
# =============================================================================

print("\n=== ML Results Sorting ===")

experiment_results = [
    {"id": 1, "model": "ResNet", "accuracy": 0.92, "params": 25_000_000},
    {"id": 2, "model": "EfficientNet", "accuracy": 0.94, "params": 5_000_000},
    {"id": 3, "model": "ViT", "accuracy": 0.95, "params": 86_000_000},
    {"id": 4, "model": "MobileNet", "accuracy": 0.88, "params": 3_000_000},
]

# Best accuracy
best_acc = max(experiment_results, key=lambda x: x["accuracy"])
print(f"Best accuracy: {best_acc['model']} ({best_acc['accuracy']})")

# Most efficient (accuracy / params)
most_efficient = max(experiment_results, 
                     key=lambda x: x["accuracy"] / x["params"])
print(f"Most efficient: {most_efficient['model']}")

# Smallest model with accuracy > 0.9
small_good = min(
    filter(lambda x: x["accuracy"] > 0.9, experiment_results),
    key=lambda x: x["params"]
)
print(f"Smallest good model: {small_good['model']} ({small_good['params']:,} params)")
