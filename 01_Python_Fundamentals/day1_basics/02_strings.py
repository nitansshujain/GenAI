"""
Day 1: Strings
===============
Strings are crucial for NLP/LLMs - you'll work with text constantly!
"""

# =============================================================================
# CREATING STRINGS
# =============================================================================

# Single or double quotes
single = 'Hello'
double = "World"

# Multi-line strings (great for LLM prompts!) - indentation is important
prompt = """
You are a helpful assistant.
Please answer the following question:
What is machine learning?
"""
print(prompt)

# Raw strings (ignore escape characters) - use for file paths, regex patterns, etc.
path = r"C:\Users\name\folder"  # Backslashes are literal
print(f"Raw string path: {path}")


# =============================================================================
# STRING OPERATIONS
# =============================================================================

text = "Hello, World!"

# Length
print(f"Length: {len(text)}")  # 13

# Case conversion
print(f"Upper: {text.upper()}")      # HELLO, WORLD!
print(f"Lower: {text.lower()}")      # hello, world!
print(f"Title: {text.title()}")      # Hello, World! - capitalize the first letter of each word
print(f"Capitalize: {'hello world'.capitalize()}")  # Hello world - capitalize the first letter of the string

# Strip whitespace (very common in text preprocessing)
messy = "  hello world  \n"
print(f"Original: '{messy}'") # Original string with whitespace and newline
print(f"Strip: '{messy.strip()}'") # Remove whitespace and newline from the beginning and end of the string
print(f"Left strip: '{messy.lstrip()}'") # Remove whitespace and newline from the beginning of the string
print(f"Right strip: '{messy.rstrip()}'") # Remove whitespace and newline from the end of the string


# =============================================================================
# STRING SLICING
# =============================================================================

text = "Hello World"
#       0123456789...

print(f"text = '{text}'") # text = 'Hello World'
print(f"text[0] = '{text[0]}'")       # H (first char)
print(f"text[-1] = '{text[-1]}'")     # d (last char) - last character of the string
print(f"text[0:5] = '{text[0:5]}'")   # Hello (index 0-4) - slicing the string from index 0 to 4
print(f"text[6:] = '{text[6:]}'")     # World (index 6 to end) - slicing the string from index 6 to the end
print(f"text[:5] = '{text[:5]}'")     # Hello (start to index 4) - slicing the string from the beginning to index 4
print(f"text[::2] = '{text[::2]}'")   # HloWrd (every 2nd char) - slicing the string with a step of 2
print(f"text[::-1] = '{text[::-1]}'") # dlroW olleH (reverse) - slicing the string in reverse order     


# =============================================================================
# STRING METHODS
# =============================================================================

text = "I love machine learning and deep learning"

# Find and replace
print(f"Find 'learning': {text.find('learning')}")  # 15 (first occurrence) - find the first occurrence of the substring 'learning' in the string
print(f"Count 'learning': {text.count('learning')}")  # 2 - count the number of occurrences of the substring 'learning' in the string
print(f"Replace: {text.replace('learning', 'AI')}") # replace the substring 'learning' with 'AI' in the string

# Split and join
words = text.split()  # Split by whitespace
print(f"Words: {words}") # ['I', 'love', 'machine', 'learning', 'and', 'deep', 'learning'] - split the string into a list of words

csv_data = "apple,banana,orange"
items = csv_data.split(',')
print(f"CSV split: {items}") # ['apple', 'banana', 'orange'] - split the string into a list of items

# Join - opposite of split
words = ['Hello', 'World']
joined = ' '.join(words)
print(f"Joined: '{joined}'") # 'I love machine learning and deep learning' - join the list of words into a string

# Join with different separators
print(f"Comma join: {','.join(words)}")
newline_joined = '\n'.join(words)  # Note: backslash not allowed directly in f-string
print(f"Newline join: {newline_joined}")


# =============================================================================
# STRING CHECKING
# =============================================================================

text = "Hello123"

print(f"'Hello'.isalpha() = {'Hello'.isalpha()}")   # True - check if the string is alphabetic
print(f"'123'.isdigit() = {'123'.isdigit()}")       # True
print(f"'Hello123'.isalnum() = {'Hello123'.isalnum()}")  # True
print(f"'hello'.islower() = {'hello'.islower()}")   # True
print(f"'HELLO'.isupper() = {'HELLO'.isupper()}")   # True

# Check start/end
filename = "model_v2.py"
print(f"Starts with 'model': {filename.startswith('model')}")
print(f"Ends with '.py': {filename.endswith('.py')}")

# Check membership
print(f"'machine' in 'machine learning': {'machine' in 'machine learning'}")


# =============================================================================
# STRING FORMATTING (F-STRINGS - ALWAYS USE THIS!)
# =============================================================================

name = "Nitansshu"
score = 95.5678
count = 42

# Basic f-string
print(f"Name: {name}, Score: {score}")

# Number formatting
print(f"Score (2 decimals): {score:.2f}")      # 95.57

# This prints the score as a percentage with two decimal places:
# - score/100 converts the score (e.g., 95.5678) to a fraction (e.g., 0.955678).
# - :.2% formats it as a percentage with 2 decimal places.
print(f"Score (percentage): {score/100:.2%}")  # Output: Score (percentage): 95.57%

print(f"Count (padded): {count:05d}")          # 00042 - pad the count with 0s to make it 5 digits long

# Expressions in f-strings
print(f"2 + 3 = {2 + 3}")
print(f"Name uppercase: {name.upper()}")

# Alignment
print(f"{'Left':<10}|{'Center':^10}|{'Right':>10}") # Left      |  Center  |     Right - align the text to the left, center, and right respectively
# Left      |  Center  |     Right


# =============================================================================
# PRACTICAL: TEXT PREPROCESSING FOR NLP
# =============================================================================

def preprocess_for_nlp(text):
    """Basic text preprocessing for NLP tasks."""
    # Convert to lowercase
    text = text.lower()
    
    # Remove extra whitespace
    text = ' '.join(text.split())
    
    # Remove punctuation (simple approach)
    import string
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    return text


raw_text = "  Hello, World! This is a TEST...  "
clean_text = preprocess_for_nlp(raw_text)
print(f"\nOriginal: '{raw_text}'")
print(f"Cleaned: '{clean_text}'")


# =============================================================================
# PRACTICE EXERCISES
# =============================================================================

# Exercise 1: Create a prompt template
def create_prompt(question, context=""):
    """Create a prompt for an LLM."""
    prompt = f"""Answer the question based on the context provided.

Context: {context if context else 'No context provided.'}

Question: {question}

Answer:"""
    return prompt

question = "What is Python?"
context = "Python is a programming language known for its simplicity."
print(create_prompt(question, context))
