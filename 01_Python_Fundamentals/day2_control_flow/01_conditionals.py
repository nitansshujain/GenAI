"""
Day 2: Conditionals (if/elif/else)
===================================
Decision making in Python.
"""

# =============================================================================
# BASIC IF/ELSE
# =============================================================================

score = 0.85

if score >= 0.9:
    print("Excellent model!")
elif score >= 0.8:
    print("Good model")
elif score >= 0.7:
    print("Acceptable model")
else:
    print("Model needs improvement")


# =============================================================================
# TERNARY OPERATOR (One-liner if/else)
# =============================================================================

score = 0.75

# Traditional way
if score >= 0.7:
    status = "Pass"
else:
    status = "Fail"

# Ternary way (Pythonic)
status = "Pass" if score >= 0.7 else "Fail"
print(f"Status: {status}")

# Nested ternary (use sparingly - can be hard to read)
grade = "A" if score >= 0.9 else "B" if score >= 0.8 else "C" if score >= 0.7 else "F"
print(f"Grade: {grade}")


# =============================================================================
# MULTIPLE CONDITIONS
# =============================================================================

accuracy = 0.92
loss = 0.15
epochs_trained = 50

# AND - all conditions must be true
if accuracy > 0.9 and loss < 0.2:
    print("Model is production ready!")

# OR - at least one condition must be true
if accuracy > 0.95 or epochs_trained > 100:
    print("Model is well trained")

# Complex conditions with parentheses
if (accuracy > 0.9 and loss < 0.2) or epochs_trained > 200:
    print("Model meets deployment criteria")


# =============================================================================
# CHECKING VALUES
# =============================================================================

# Checking None
result = None
if result is None:
    print("No result yet")

# Checking empty collections
data = []
if not data:  # Empty list is Falsy
    print("No data available")

data = [1, 2, 3]
if data:  # Non-empty list is Truthy
    print(f"Got {len(data)} items")

# Checking string
text = ""
if not text:
    print("Empty string")

text = "Hello"
if text:
    print(f"Text: {text}")


# =============================================================================
# TRUTHY AND FALSY VALUES
# =============================================================================

"""
FALSY values (evaluate to False):
- None
- False
- 0, 0.0, 0j (zero of any numeric type)
- "" (empty string)
- [] (empty list)
- {} (empty dict)
- set() (empty set)
- () (empty tuple)

TRUTHY: Everything else!
"""

falsy_values = [None, False, 0, 0.0, "", [], {}, set()]

print("\n=== Truthy/Falsy Check ===")
for val in falsy_values:
    print(f"bool({val!r:10}) = {bool(val)}")


# =============================================================================
# MEMBERSHIP CHECK
# =============================================================================

valid_models = ["gpt-4", "gpt-3.5", "claude-3", "gemini"]
user_model = "gpt-4"

if user_model in valid_models:
    print(f"Using {user_model}")
else:
    print(f"Invalid model: {user_model}")

# Check in dictionary keys
config = {"model": "gpt-4", "temperature": 0.7}
if "model" in config:
    print(f"Model: {config['model']}")


# =============================================================================
# MATCH STATEMENT (Python 3.10+, similar to switch/case)
# =============================================================================

# NOTE: 'match' requires Python 3.10+
# Here's the if-elif equivalent that works on all Python versions:

def get_model_size(model_name):
    """Select model size - works on all Python versions."""
    if model_name == "gpt-4":
        return "Very Large"
    elif model_name == "gpt-3.5":
        return "Large"
    elif model_name == "gpt-3.5-turbo":
        return "Medium"
    else:  # Default case
        return "Unknown"

print(f"\ngpt-4 size: {get_model_size('gpt-4')}")
print(f"unknown size: {get_model_size('some-model')}")

# Dictionary-based pattern (also common in Python):
MODEL_SIZES = {
    "gpt-4": "Very Large",
    "gpt-3.5": "Large",
    "gpt-3.5-turbo": "Medium",
}

def get_model_size_dict(model_name):
    """Dictionary-based alternative to match/switch."""
    return MODEL_SIZES.get(model_name, "Unknown")

print(f"gpt-4 (dict): {get_model_size_dict('gpt-4')}")


# =============================================================================
# PRACTICAL: Model Selection Logic
# =============================================================================

def select_model(task, budget, speed_required):
    """
    Select the best model based on requirements.
    
    Args:
        task: 'simple', 'moderate', 'complex'
        budget: 'low', 'medium', 'high'
        speed_required: bool
    
    Returns:
        Recommended model name
    """
    if task == "complex" and budget == "high":
        return "gpt-4"
    elif task == "complex" and budget in ["low", "medium"]:
        return "gpt-3.5-turbo"
    elif speed_required:
        return "gpt-3.5-turbo"
    elif task == "simple":
        return "gpt-3.5-turbo"
    else:
        return "gpt-4"


# Test the function
print("\n=== Model Selection ===")
print(f"Complex + High budget: {select_model('complex', 'high', False)}")
print(f"Simple + Speed needed: {select_model('simple', 'low', True)}")
print(f"Moderate + Medium budget: {select_model('moderate', 'medium', False)}")


# =============================================================================
# PRACTICE EXERCISE
# =============================================================================

def classify_sentiment_score(score):
    """
    Classify sentiment based on score.
    
    Args:
        score: float between -1 (negative) and 1 (positive)
    
    Returns:
        'very_negative', 'negative', 'neutral', 'positive', 'very_positive'
    """
    if score < -0.6:
        return "very_negative"
    elif score < -0.2:
        return "negative"
    elif score <= 0.2:
        return "neutral"
    elif score <= 0.6:
        return "positive"
    else:
        return "very_positive"


# Test
print("\n=== Sentiment Classification ===")
test_scores = [-0.9, -0.4, 0.0, 0.3, 0.8]
for s in test_scores:
    print(f"Score {s:+.1f}: {classify_sentiment_score(s)}")
