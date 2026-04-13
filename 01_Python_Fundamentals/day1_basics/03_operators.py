"""
Day 1: Operators
=================
Arithmetic, comparison, logical, and more.
"""

# =============================================================================
# ARITHMETIC OPERATORS
# =============================================================================

a, b = 10, 3

print("=== Arithmetic Operators ===")
print(f"{a} + {b} = {a + b}")    # 13 (addition)
print(f"{a} - {b} = {a - b}")    # 7 (subtraction)
print(f"{a} * {b} = {a * b}")    # 30 (multiplication)
print(f"{a} / {b} = {a / b}")    # 3.333... (division - always float!)
print(f"{a} // {b} = {a // b}")  # 3 (floor division - integer)
print(f"{a} % {b} = {a % b}")    # 1 (modulo - remainder)
print(f"{a} ** {b} = {a ** b}")  # 1000 (power: 10³)

# Practical use in ML
batch_size = 32
total_samples = 1000
num_batches = total_samples // batch_size  # 31 full batches
remaining = total_samples % batch_size      # 8 samples left
print(f"\nBatches: {num_batches}, Remaining: {remaining}")


# =============================================================================
# COMPARISON OPERATORS
# =============================================================================

x, y = 5, 10

print("\n=== Comparison Operators ===")
print(f"{x} == {y}: {x == y}")  # False (equal)
print(f"{x} != {y}: {x != y}")  # True (not equal)
print(f"{x} > {y}: {x > y}")    # False
print(f"{x} < {y}: {x < y}")    # True
print(f"{x} >= {y}: {x >= y}")  # False
print(f"{x} <= {y}: {x <= y}")  # True

# Chained comparisons (Pythonic!)
score = 85
print(f"\n70 <= {score} <= 90: {70 <= score <= 90}")  # True


# =============================================================================
# LOGICAL OPERATORS
# =============================================================================

print("\n=== Logical Operators ===")

a, b = True, False

print(f"True and False = {a and b}")   # False
print(f"True or False = {a or b}")     # True
print(f"not True = {not a}")           # False

# Practical: Model evaluation
accuracy = 0.92
loss = 0.15

if accuracy > 0.9 and loss < 0.2:
    print("Model is production ready!")

# Short-circuit evaluation
# Python stops evaluating as soon as result is determined
def check():
    print("check() was called")
    return True

# If first condition is False, check() is never called
result = False and check()  # check() NOT called
print(f"Short-circuit result: {result}")


# =============================================================================
# ASSIGNMENT OPERATORS
# =============================================================================

print("\n=== Assignment Operators ===")

x = 10
print(f"x = {x}")

x += 5   # x = x + 5
print(f"x += 5: {x}")  # 15

x -= 3   # x = x - 3
print(f"x -= 3: {x}")  # 12

x *= 2   # x = x * 2
print(f"x *= 2: {x}")  # 24

x /= 4   # x = x / 4
print(f"x /= 4: {x}")  # 6.0

x //= 2  # x = x // 2
print(f"x //= 2: {x}") # 3.0

x **= 2  # x = x ** 2
print(f"x **= 2: {x}") # 9.0


# =============================================================================
# IDENTITY OPERATORS (is, is not)
# =============================================================================

print("\n=== Identity Operators ===")

# 'is' checks if same object in memory
# '==' checks if values are equal

a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(f"a == b: {a == b}")  # True (same values)
print(f"a is b: {a is b}")  # False (different objects)
print(f"a is c: {a is c}")  # True (same object)

# ALWAYS use 'is' for None checks
value = None
if value is None:
    print("value is None")

# Avoid: if value == None (works but not Pythonic)


# =============================================================================
# MEMBERSHIP OPERATORS (in, not in)
# =============================================================================

print("\n=== Membership Operators ===")

models = ["gpt-4", "claude-3", "gemini"]

print(f"'gpt-4' in models: {'gpt-4' in models}")      # True
print(f"'gpt-5' in models: {'gpt-5' in models}")      # False
print(f"'gpt-5' not in models: {'gpt-5' not in models}")  # True

# Works with strings too
text = "machine learning"
print(f"'machine' in '{text}': {'machine' in text}")  # True

# Works with dictionaries (checks keys)
config = {"model": "gpt-4", "temp": 0.7}
print(f"'model' in config: {'model' in config}")  # True
print(f"0.7 in config: {0.7 in config}")  # False (0.7 is a value, not key)


# =============================================================================
# BITWISE OPERATORS (used in some ML optimizations)
# =============================================================================

print("\n=== Bitwise Operators ===")

a, b = 5, 3  # 5 = 101, 3 = 011 in binary

print(f"{a} & {b} = {a & b}")   # 1 (AND: 101 & 011 = 001)
print(f"{a} | {b} = {a | b}")   # 7 (OR: 101 | 011 = 111)
print(f"{a} ^ {b} = {a ^ b}")   # 6 (XOR: 101 ^ 011 = 110)
print(f"~{a} = {~a}")           # -6 (NOT)
print(f"{a} << 1 = {a << 1}")   # 10 (left shift: multiply by 2)
print(f"{a} >> 1 = {a >> 1}")   # 2 (right shift: divide by 2)


# =============================================================================
# PRACTICAL: MATH OPERATIONS FOR ML
# =============================================================================

import math

print("\n=== Math Operations for ML ===")

# Common operations
print(f"sqrt(16) = {math.sqrt(16)}")      # 4.0
print(f"ceil(4.2) = {math.ceil(4.2)}")    # 5
print(f"floor(4.8) = {math.floor(4.8)}")  # 4
print(f"abs(-5) = {abs(-5)}")             # 5
print(f"round(3.7) = {round(3.7)}")       # 4
print(f"round(3.14159, 2) = {round(3.14159, 2)}")  # 3.14

# Exponential and logarithm (used in neural networks)
print(f"e^2 = {math.exp(2):.4f}")         # 7.3891
print(f"log(e^2) = {math.log(math.exp(2)):.4f}")  # 2.0
print(f"log10(100) = {math.log10(100)}")  # 2.0

# Working with lists
numbers = [1, 5, 3, 9, 2]
print(f"\nList: {numbers}")
print(f"max: {max(numbers)}")   # 9
print(f"min: {min(numbers)}")   # 1
print(f"sum: {sum(numbers)}")   # 20
print(f"avg: {sum(numbers)/len(numbers)}")  # 4.0


# =============================================================================
# PRACTICE: Calculate model metrics
# =============================================================================

# Given predictions and actual values
predictions = [1, 0, 1, 1, 0, 1, 0, 0, 1, 1]
actuals =     [1, 0, 0, 1, 0, 1, 1, 0, 1, 0]

# Calculate accuracy
correct = sum(p == a for p, a in zip(predictions, actuals))
total = len(predictions)
accuracy = correct / total

print(f"\n=== Model Metrics ===")
print(f"Predictions: {predictions}")
print(f"Actuals:     {actuals}")
print(f"Correct: {correct}/{total}")
print(f"Accuracy: {accuracy:.2%}")  # 70.00%
