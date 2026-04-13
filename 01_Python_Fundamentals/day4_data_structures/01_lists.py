"""
Day 4: Lists
=============
Lists are mutable, ordered collections - heavily used in ML for data.
"""

# =============================================================================
# CREATING LISTS
# =============================================================================

# Empty list
empty = []
empty2 = list()

# List with elements
numbers = [1, 2, 3, 4, 5]
models = ["gpt-4", "claude-3", "gemini"]
mixed = [1, "hello", 3.14, True, None]

# List from range
sequence = list(range(10))  # [0, 1, 2, ..., 9]

# List from string
chars = list("hello")  # ['h', 'e', 'l', 'l', 'o']

print("=== Creating Lists ===")
print(f"numbers: {numbers}")
print(f"sequence: {sequence}")
print(f"chars: {chars}")


# =============================================================================
# ACCESSING ELEMENTS (INDEXING)
# =============================================================================

print("\n=== Indexing ===")
nums = [10, 20, 30, 40, 50]
#       0   1   2   3   4   (positive index)
#      -5  -4  -3  -2  -1   (negative index)

print(f"nums = {nums}")
print(f"nums[0] = {nums[0]}")    # First element
print(f"nums[-1] = {nums[-1]}")  # Last element
print(f"nums[2] = {nums[2]}")    # Third element


# =============================================================================
# SLICING
# =============================================================================

print("\n=== Slicing ===")
nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(f"nums = {nums}")
print(f"nums[2:5] = {nums[2:5]}")      # [2, 3, 4]
print(f"nums[:4] = {nums[:4]}")        # [0, 1, 2, 3]
print(f"nums[6:] = {nums[6:]}")        # [6, 7, 8, 9]
print(f"nums[::2] = {nums[::2]}")      # [0, 2, 4, 6, 8] (every 2nd)
print(f"nums[::-1] = {nums[::-1]}")    # [9, 8, 7, ...] (reversed)
print(f"nums[-3:] = {nums[-3:]}")      # [7, 8, 9] (last 3)


# =============================================================================
# MODIFYING LISTS
# =============================================================================

print("\n=== Modifying Lists ===")
nums = [1, 2, 3]

# Change element
nums[0] = 10
print(f"After nums[0] = 10: {nums}")

# Append (add to end)
nums.append(4)
print(f"After append(4): {nums}")

# Insert at position
nums.insert(1, 99)
print(f"After insert(1, 99): {nums}")

# Extend (add multiple elements)
nums.extend([5, 6, 7])
print(f"After extend([5, 6, 7]): {nums}")

# Remove by value
nums.remove(99)
print(f"After remove(99): {nums}")

# Remove by index (pop)
popped = nums.pop()  # Remove and return last
print(f"After pop(): {nums}, popped value: {popped}")

popped = nums.pop(0)  # Remove and return at index
print(f"After pop(0): {nums}, popped value: {popped}")

# Clear all
copy_nums = nums.copy()
copy_nums.clear()
print(f"After clear(): {copy_nums}")


# =============================================================================
# LIST OPERATIONS
# =============================================================================

print("\n=== List Operations ===")

a = [1, 2, 3]
b = [4, 5, 6]

# Concatenation
print(f"{a} + {b} = {a + b}")

# Repetition
print(f"{a} * 3 = {a * 3}")

# Length
print(f"len({a}) = {len(a)}")

# Membership
print(f"2 in {a} = {2 in a}")
print(f"5 in {a} = {5 in a}")

# Count occurrences
nums = [1, 2, 2, 3, 2, 4]
print(f"nums.count(2) = {nums.count(2)}")

# Find index
print(f"nums.index(3) = {nums.index(3)}")


# =============================================================================
# SORTING
# =============================================================================

print("\n=== Sorting ===")

nums = [3, 1, 4, 1, 5, 9, 2, 6]

# In-place sorting (modifies original)
nums.sort()
print(f"After sort(): {nums}")

nums.sort(reverse=True)
print(f"After sort(reverse=True): {nums}")

# Sorted (returns new list, original unchanged)
nums = [3, 1, 4, 1, 5, 9, 2, 6]
sorted_nums = sorted(nums)
print(f"sorted(): {sorted_nums}, original: {nums}")

# Sort by custom key
words = ["apple", "Banana", "cherry"]
print(f"Case-insensitive sort: {sorted(words, key=str.lower)}")

# Sort list of dicts
models = [
    {"name": "gpt-4", "score": 95},
    {"name": "claude", "score": 92},
    {"name": "gemini", "score": 88}
]
sorted_models = sorted(models, key=lambda x: x["score"], reverse=True)
print(f"Models by score: {[m['name'] for m in sorted_models]}")


# =============================================================================
# COPYING LISTS
# =============================================================================

print("\n=== Copying Lists ===")

original = [1, 2, [3, 4]]

# Assignment (NOT a copy - same object!)
ref = original
ref[0] = 99
print(f"After ref[0] = 99, original: {original}")  # Changed!

# Shallow copy
original = [1, 2, [3, 4]]
shallow = original.copy()  # or list(original) or original[:]
shallow[0] = 99
print(f"After shallow[0] = 99, original: {original}")  # Unchanged

# But nested objects are still shared!
shallow[2][0] = 99
print(f"After shallow[2][0] = 99, original: {original}")  # Nested changed!

# Deep copy (completely independent)
import copy
original = [1, 2, [3, 4]]
deep = copy.deepcopy(original)
deep[2][0] = 99
print(f"After deep copy modification, original: {original}")  # Unchanged!


# =============================================================================
# USEFUL LIST METHODS
# =============================================================================

print("\n=== Useful Methods ===")

nums = [3, 1, 4, 1, 5]
print(f"min: {min(nums)}, max: {max(nums)}, sum: {sum(nums)}")
print(f"avg: {sum(nums)/len(nums):.2f}")

# Reverse in-place
nums.reverse()
print(f"After reverse(): {nums}")

# Any / All
bools = [True, True, False]
print(f"any({bools}): {any(bools)}")  # True if any True
print(f"all({bools}): {all(bools)}")  # True if all True

# Zip lists
names = ["Alice", "Bob", "Charlie"]
scores = [95, 88, 92]
combined = list(zip(names, scores))
print(f"zip: {combined}")


# =============================================================================
# PRACTICAL: BATCH PROCESSING
# =============================================================================

print("\n=== Batch Processing ===")

def create_batches(data, batch_size):
    """Split data into batches."""
    batches = []
    for i in range(0, len(data), batch_size):
        batch = data[i:i + batch_size]
        batches.append(batch)
    return batches


data = list(range(10))
batches = create_batches(data, 3)
print(f"Data: {data}")
print(f"Batches (size 3): {batches}")


# =============================================================================
# COMMON PATTERNS
# =============================================================================

print("\n=== Common Patterns ===")

# Find indices of elements matching condition
nums = [10, 25, 8, 30, 15, 5]
indices = [i for i, x in enumerate(nums) if x > 15]
print(f"Indices where value > 15: {indices}")

# Get top N elements
sorted_desc = sorted(nums, reverse=True)
top_3 = sorted_desc[:3]
print(f"Top 3 values: {top_3}")

# Flatten nested list
nested = [[1, 2], [3, 4], [5, 6]]
flat = [item for sublist in nested for item in sublist]
print(f"Flattened: {flat}")

# Remove duplicates (preserve order)
with_dups = [1, 2, 2, 3, 1, 4, 3, 5]
unique = list(dict.fromkeys(with_dups))
print(f"Unique (ordered): {unique}")
