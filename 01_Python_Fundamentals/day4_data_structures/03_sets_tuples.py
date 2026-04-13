"""
Day 4: Sets and Tuples
=======================
Sets for unique collections, Tuples for immutable sequences.
"""

# =============================================================================
# SETS - Unordered collection of unique elements
# =============================================================================

print("=" * 50)
print("SETS")
print("=" * 50)

# Creating sets
empty_set = set()  # Note: {} creates empty dict, not set!
numbers = {1, 2, 3, 4, 5}
from_list = set([1, 2, 2, 3, 3, 3])  # Duplicates removed

print("\n=== Creating Sets ===")
print(f"numbers: {numbers}")
print(f"from_list (duplicates removed): {from_list}")


# =============================================================================
# SET OPERATIONS
# =============================================================================

print("\n=== Set Operations ===")

# Add and remove
s = {1, 2, 3}
s.add(4)
print(f"After add(4): {s}")

s.remove(4)  # Raises error if not found
print(f"After remove(4): {s}")

s.discard(99)  # No error if not found
print(f"After discard(99): {s}")

popped = s.pop()  # Remove and return arbitrary element
print(f"After pop(): {s}, popped: {popped}")


# =============================================================================
# SET MATHEMATICS (Very useful for ML data operations!)
# =============================================================================

print("\n=== Set Mathematics ===")

a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

# Union (all elements from both)
print(f"Union: {a | b}")
print(f"Union: {a.union(b)}")

# Intersection (elements in both)
print(f"Intersection: {a & b}")
print(f"Intersection: {a.intersection(b)}")

# Difference (elements in a but not in b)
print(f"Difference (a - b): {a - b}")
print(f"Difference (b - a): {b - a}")

# Symmetric difference (elements in either but not both)
print(f"Symmetric difference: {a ^ b}")

# Subset and superset
x = {1, 2}
y = {1, 2, 3, 4, 5}
print(f"\n{x} is subset of {y}: {x.issubset(y)}")
print(f"{y} is superset of {x}: {y.issuperset(x)}")


# =============================================================================
# PRACTICAL: DATA DEDUPLICATION
# =============================================================================

print("\n=== Practical: Data Deduplication ===")

# Find unique users who used both features
feature_a_users = {"user1", "user2", "user3", "user4"}
feature_b_users = {"user3", "user4", "user5", "user6"}

# Users who used both features
both = feature_a_users & feature_b_users
print(f"Used both: {both}")

# Users who used only feature A
only_a = feature_a_users - feature_b_users
print(f"Only feature A: {only_a}")

# All unique users
all_users = feature_a_users | feature_b_users
print(f"All users: {all_users}")


# =============================================================================
# SET COMPREHENSION
# =============================================================================

print("\n=== Set Comprehension ===")

# Unique squares
squares = {x**2 for x in range(-3, 4)}
print(f"Unique squares: {squares}")

# Filter with set comprehension
words = ["Hello", "World", "HELLO", "world"]
unique_lower = {w.lower() for w in words}
print(f"Unique lowercase: {unique_lower}")


# =============================================================================
# FROZEN SET (Immutable set - can be dict key)
# =============================================================================

print("\n=== Frozen Set ===")

fs = frozenset([1, 2, 3])
print(f"Frozen set: {fs}")
# fs.add(4)  # ERROR! Cannot modify

# Can use as dictionary key
cache = {
    frozenset(["gpt-4", "chat"]): "result1",
    frozenset(["claude", "code"]): "result2"
}
print(f"Cache lookup: {cache[frozenset(['gpt-4', 'chat'])]}")


print("\n" + "=" * 50)
print("TUPLES")
print("=" * 50)

# =============================================================================
# TUPLES - Immutable ordered sequences
# =============================================================================

# Creating tuples
empty = ()
single = (1,)  # Note the comma! (1) is just 1
multiple = (1, 2, 3)
without_parens = 1, 2, 3  # Parentheses are optional
from_list = tuple([1, 2, 3])

print("\n=== Creating Tuples ===")
print(f"single: {single}")
print(f"multiple: {multiple}")
print(f"without_parens: {without_parens}")


# =============================================================================
# ACCESSING ELEMENTS
# =============================================================================

print("\n=== Accessing Elements ===")

point = (10, 20, 30)
print(f"point = {point}")
print(f"point[0] = {point[0]}")
print(f"point[-1] = {point[-1]}")
print(f"point[1:] = {point[1:]}")


# =============================================================================
# TUPLE UNPACKING (Very common in Python!)
# =============================================================================

print("\n=== Tuple Unpacking ===")

# Basic unpacking
x, y, z = (1, 2, 3)
print(f"x={x}, y={y}, z={z}")

# Swap variables
a, b = 1, 2
a, b = b, a
print(f"After swap: a={a}, b={b}")

# Unpacking in loops
points = [(0, 0), (1, 1), (2, 4)]
for x, y in points:
    print(f"Point: ({x}, {y})")

# Extended unpacking with *
first, *rest = [1, 2, 3, 4, 5]
print(f"first={first}, rest={rest}")

first, *middle, last = [1, 2, 3, 4, 5]
print(f"first={first}, middle={middle}, last={last}")


# =============================================================================
# TUPLE VS LIST
# =============================================================================

print("\n=== Tuple vs List ===")

"""
Use TUPLE when:
- Data shouldn't change (coordinates, RGB values, etc.)
- Returning multiple values from function
- Dictionary keys (lists can't be keys)
- Slightly better performance

Use LIST when:
- Data needs to be modified
- Order matters and items will change
- Need append, extend, sort, etc.
"""

# Tuple as dict key (list cannot!)
locations = {
    (40.7128, -74.0060): "New York",
    (34.0522, -118.2437): "Los Angeles"
}
print(f"Location lookup: {locations[(40.7128, -74.0060)]}")


# =============================================================================
# NAMED TUPLES (Better than regular tuples)
# =============================================================================

print("\n=== Named Tuples ===")

from collections import namedtuple

# Define a named tuple type
Point = namedtuple("Point", ["x", "y"])
Model = namedtuple("Model", ["name", "accuracy", "params"])

# Create instances
p = Point(10, 20)
print(f"Point: {p}")
print(f"p.x = {p.x}, p.y = {p.y}")

m = Model("gpt-4", 0.95, 1_700_000_000_000)
print(f"Model: {m.name}, Accuracy: {m.accuracy}")

# Can still use index
print(f"p[0] = {p[0]}, p[1] = {p[1]}")

# Convert to dict
print(f"As dict: {m._asdict()}")


# =============================================================================
# PRACTICAL: ML DATA STRUCTURES
# =============================================================================

print("\n=== Practical: ML Data Structures ===")

# Training results as named tuples
TrainResult = namedtuple("TrainResult", ["epoch", "loss", "accuracy", "val_loss", "val_accuracy"])

history = [
    TrainResult(1, 0.8, 0.65, 0.85, 0.60),
    TrainResult(2, 0.5, 0.78, 0.55, 0.75),
    TrainResult(3, 0.3, 0.85, 0.35, 0.82),
    TrainResult(4, 0.2, 0.90, 0.28, 0.87),
    TrainResult(5, 0.1, 0.95, 0.22, 0.89),
]

# Find best epoch by validation accuracy
best = max(history, key=lambda r: r.val_accuracy)
print(f"Best epoch: {best.epoch} (val_acc: {best.val_accuracy})")

# Check for overfitting (train acc >> val acc)
for result in history:
    gap = result.accuracy - result.val_accuracy
    status = "⚠️ Overfitting!" if gap > 0.05 else "✓ OK"
    print(f"Epoch {result.epoch}: gap={gap:.2f} {status}")


# =============================================================================
# COMPARISON: LIST vs TUPLE vs SET
# =============================================================================

print("\n=== Comparison ===")

print("""
| Feature      | List       | Tuple      | Set        |
|--------------|------------|------------|------------|
| Ordered      | Yes        | Yes        | No         |
| Mutable      | Yes        | No         | Yes        |
| Duplicates   | Yes        | Yes        | No         |
| Indexable    | Yes        | Yes        | No         |
| Dict Key     | No         | Yes        | No (frozen)|
| Use Case     | Collections| Fixed data | Unique vals|
""")
