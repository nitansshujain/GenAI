"""
Day 1: Variables and Data Types
===============================
Python is dynamically typed - no need to declare types like Java.
"""

# =============================================================================
# BASIC DATA TYPES
# =============================================================================

# Integer
age = 25
print(f"age = {age}, type = {type(age)}")  # <class 'int'>

# Float
salary = 75000.50
print(f"salary = {salary}, type = {type(salary)}")  # <class 'float'>

# String
name = "Nitansshu"
print(f"name = {name}, type = {type(name)}")  # <class 'str'>

# Boolean
is_active = True
print(f"is_active = {is_active}, type = {type(is_active)}")  # <class 'bool'>

# None (Python's null)
result = None
print(f"result = {result}, type = {type(result)}")  # <class 'NoneType'>


# =============================================================================
# MULTIPLE ASSIGNMENT
# =============================================================================

# Assign multiple variables at once
x, y, z = 1, 2, 3
print(f"x={x}, y={y}, z={z}")

# Same value to multiple variables
a = b = c = 0
print(f"a={a}, b={b}, c={c}")

# Swap variables (no temp needed - Pythonic!)
x, y = 10, 20
print(f"Before swap: x={x}, y={y}")
x, y = y, x
print(f"After swap: x={x}, y={y}")


# =============================================================================
# TYPE CONVERSION
# =============================================================================

# String to number
num_str = "42"
num_int = int(num_str)
num_float = float(num_str)
print(f"String '{num_str}' -> int: {num_int}, float: {num_float}")

# Number to string
number = 3.14159
text = str(number)
print(f"Number {number} -> string: '{text}'")

# Boolean conversion
print(f"bool(1) = {bool(1)}")      # True
print(f"bool(0) = {bool(0)}")      # False
print(f"bool('') = {bool('')}")    # False (empty string)
print(f"bool('hi') = {bool('hi')}") # True (non-empty string)


# =============================================================================
# CHECKING TYPES
# =============================================================================

value = 42

# Using type()
if type(value) == int:
    print("value is an integer")

# Using isinstance() - preferred, works with inheritance
if isinstance(value, int):
    print("value is an instance of int")

# Check for multiple types
if isinstance(value, (int, float)):
    print("value is a number")


# =============================================================================
# PRACTICE: Try modifying these!
# =============================================================================

# TODO: Create variables for a model configuration
model_name = "gpt-4"
temperature = 0.7
max_tokens = 100
is_streaming = False

print("\n--- Model Config ---")
print(f"Model: {model_name}")
print(f"Temperature: {temperature}")
print(f"Max Tokens: {max_tokens}")
print(f"Streaming: {is_streaming}")
