"""
☕→🐍 JAVA vs PYTHON: Complete Syntax Comparison
=================================================

This file compares Java and Python syntax side-by-side.
Perfect for Java developers transitioning to Python/GenAI.
"""

print("=" * 70)
print("☕→🐍 JAVA vs PYTHON COMPARISON")
print("=" * 70)

# =============================================================================
# 1. HELLO WORLD
# =============================================================================

print("\n" + "=" * 70)
print("1. HELLO WORLD")
print("=" * 70)

HELLO_WORLD = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│              JAVA                   │              PYTHON                 │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ public class HelloWorld {           │ print("Hello, World!")              │
│     public static void main(        │                                     │
│         String[] args) {            │                                     │
│         System.out.println(         │                                     │
│             "Hello, World!");       │                                     │
│     }                               │                                     │
│ }                                   │                                     │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ Lines: 7                            │ Lines: 1                            │
│ File: HelloWorld.java               │ File: hello.py (any name)           │
│ Compile: javac HelloWorld.java      │ Run: python hello.py                │
│ Run: java HelloWorld                │                                     │
└─────────────────────────────────────┴─────────────────────────────────────┘
"""
print(HELLO_WORLD)

# Python example
print("Hello, World!")  # That's it!

# =============================================================================
# 2. VARIABLES & DATA TYPES
# =============================================================================

print("\n" + "=" * 70)
print("2. VARIABLES & DATA TYPES")
print("=" * 70)

VARIABLES = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│              JAVA                   │              PYTHON                 │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ // Must declare type                │ # No type declaration needed        │
│ int count = 10;                     │ count = 10                          │
│ double price = 19.99;               │ price = 19.99                       │
│ String name = "Java";               │ name = "Python"                     │
│ boolean isActive = true;            │ is_active = True  # Capital T       │
│ char letter = 'A';                  │ letter = 'A'  # Same as string      │
│                                     │                                     │
│ // Final (constant)                 │ # Convention: UPPER_CASE            │
│ final int MAX = 100;                │ MAX = 100  # No enforcement         │
│                                     │                                     │
│ // Null                             │ # None                              │
│ String s = null;                    │ s = None                            │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ Type inference (Java 10+):          │ Type hints (optional):              │
│ var name = "Java";                  │ name: str = "Python"                │
│ var count = 10;                     │ count: int = 10                     │
└─────────────────────────────────────┴─────────────────────────────────────┘
"""
print(VARIABLES)

# Python examples
count = 10
price = 19.99
name = "Python"
is_active = True
MAX_VALUE = 100  # Convention for constants

# Type hints (optional but recommended for GenAI code)
from typing import Optional, List, Dict

user_count: int = 10
api_key: Optional[str] = None
items: List[str] = ["a", "b", "c"]
config: Dict[str, int] = {"timeout": 30}

print(f"count={count}, price={price}, name={name}")
print(f"Type hints example: user_count={user_count}")

# =============================================================================
# 3. STRINGS
# =============================================================================

print("\n" + "=" * 70)
print("3. STRINGS")
print("=" * 70)

STRINGS = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│              JAVA                   │              PYTHON                 │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ // Concatenation                    │ # Concatenation                     │
│ String s = "Hello" + " World";      │ s = "Hello" + " World"              │
│                                     │                                     │
│ // Format                           │ # f-strings (Python 3.6+)           │
│ String.format("Hi %s", name);       │ f"Hi {name}"                        │
│                                     │                                     │
│ // Multi-line (Java 15+)            │ # Multi-line                        │
│ String text = \"\"\"                │ text = \"\"\"                       │
│     Multi-line                      │     Multi-line                      │
│     string\"\"\";                   │     string\"\"\"                    │
│                                     │                                     │
│ // Length                           │ # Length                            │
│ s.length()                          │ len(s)                              │
│                                     │                                     │
│ // Substring                        │ # Slicing                           │
│ s.substring(0, 5)                   │ s[0:5] or s[:5]                     │
│                                     │                                     │
│ // Contains                         │ # Contains                          │
│ s.contains("Hello")                 │ "Hello" in s                        │
│                                     │                                     │
│ // Split                            │ # Split                             │
│ s.split(",")                        │ s.split(",")                        │
└─────────────────────────────────────┴─────────────────────────────────────┘
"""
print(STRINGS)

# Python examples
name = "Nitansshu"
greeting = f"Hello, {name}!"  # f-strings - VERY common in GenAI
print(greeting)

text = "Hello World"
print(f"Length: {len(text)}")
print(f"Slice [0:5]: {text[0:5]}")
print(f"'World' in text: {'World' in text}")

# Multi-line strings (used A LOT in prompts!)
prompt = """You are a helpful assistant.
Your task is to answer questions.
Be concise and accurate."""
print(f"Prompt:\n{prompt}")

# =============================================================================
# 4. COLLECTIONS
# =============================================================================

print("\n" + "=" * 70)
print("4. COLLECTIONS")
print("=" * 70)

COLLECTIONS = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│              JAVA                   │              PYTHON                 │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ // List                             │ # List (mutable)                    │
│ List<String> list =                 │ my_list = ["a", "b", "c"]           │
│     new ArrayList<>();              │                                     │
│ list.add("item");                   │ my_list.append("item")              │
│ list.get(0);                        │ my_list[0]                          │
│ list.size();                        │ len(my_list)                        │
│                                     │                                     │
│ // Array                            │ # Tuple (immutable)                 │
│ String[] arr = {"a", "b"};          │ my_tuple = ("a", "b")               │
│                                     │                                     │
│ // Map                              │ # Dict                              │
│ Map<String, Integer> map =          │ my_dict = {"key": 1, "key2": 2}     │
│     new HashMap<>();                │                                     │
│ map.put("key", 1);                  │ my_dict["key"] = 1                  │
│ map.get("key");                     │ my_dict["key"] or my_dict.get("key")│
│ map.containsKey("key");             │ "key" in my_dict                    │
│                                     │                                     │
│ // Set                              │ # Set                               │
│ Set<String> set =                   │ my_set = {"a", "b", "c"}            │
│     new HashSet<>();                │                                     │
│ set.add("item");                    │ my_set.add("item")                  │
└─────────────────────────────────────┴─────────────────────────────────────┘
"""
print(COLLECTIONS)

# Python examples
my_list = ["a", "b", "c"]
my_list.append("d")
print(f"List: {my_list}")

my_dict = {"model": "gpt-4", "temperature": 0.7}
my_dict["max_tokens"] = 1000
print(f"Dict: {my_dict}")

# Dict is HEAVILY used in LLM APIs!
message = {
    "role": "user",
    "content": "What is AI?"
}
print(f"LLM Message: {message}")

# =============================================================================
# 5. CONTROL FLOW
# =============================================================================

print("\n" + "=" * 70)
print("5. CONTROL FLOW")
print("=" * 70)

CONTROL_FLOW = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│              JAVA                   │              PYTHON                 │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ // If-else                          │ # If-else (no parentheses, colon!)  │
│ if (x > 0) {                        │ if x > 0:                           │
│     doSomething();                  │     do_something()                  │
│ } else if (x < 0) {                 │ elif x < 0:                         │
│     doOther();                      │     do_other()                      │
│ } else {                            │ else:                               │
│     doDefault();                    │     do_default()                    │
│ }                                   │                                     │
│                                     │                                     │
│ // For loop                         │ # For loop                          │
│ for (int i = 0; i < 10; i++) {      │ for i in range(10):                 │
│     System.out.println(i);          │     print(i)                        │
│ }                                   │                                     │
│                                     │                                     │
│ // For-each                         │ # For-each                          │
│ for (String item : list) {          │ for item in my_list:                │
│     System.out.println(item);       │     print(item)                     │
│ }                                   │                                     │
│                                     │                                     │
│ // While                            │ # While                             │
│ while (condition) {                 │ while condition:                    │
│     doSomething();                  │     do_something()                  │
│ }                                   │                                     │
│                                     │                                     │
│ // Switch (Java 14+)                │ # Match (Python 3.10+)              │
│ switch (value) {                    │ match value:                        │
│     case 1 -> "one";                │     case 1: return "one"            │
│     case 2 -> "two";                │     case 2: return "two"            │
│     default -> "other";             │     case _: return "other"          │
│ }                                   │                                     │
└─────────────────────────────────────┴─────────────────────────────────────┘
"""
print(CONTROL_FLOW)

# Python examples
x = 5
if x > 0:
    print("Positive")
elif x < 0:
    print("Negative")
else:
    print("Zero")

# For loop with range
for i in range(3):
    print(f"  Index: {i}")

# For loop with enumerate (like Java's for-each with index)
items = ["apple", "banana", "cherry"]
for i, item in enumerate(items):
    print(f"  {i}: {item}")

# =============================================================================
# 6. FUNCTIONS / METHODS
# =============================================================================

print("\n" + "=" * 70)
print("6. FUNCTIONS / METHODS")
print("=" * 70)

FUNCTIONS = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│              JAVA                   │              PYTHON                 │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ // Method definition                │ # Function definition               │
│ public int add(int a, int b) {      │ def add(a, b):                      │
│     return a + b;                   │     return a + b                    │
│ }                                   │                                     │
│                                     │                                     │
│ // With type hints                  │ # With type hints                   │
│ public int add(int a, int b)        │ def add(a: int, b: int) -> int:     │
│                                     │     return a + b                    │
│                                     │                                     │
│ // Default parameters               │ # Default parameters                │
│ // Java: overloading                │ def greet(name, msg="Hello"):       │
│ public void greet(String name) {    │     return f"{msg}, {name}"         │
│     greet(name, "Hello");           │                                     │
│ }                                   │                                     │
│ public void greet(String name,      │                                     │
│     String msg) {                   │                                     │
│     // ...                          │                                     │
│ }                                   │                                     │
│                                     │                                     │
│ // Varargs                          │ # *args, **kwargs                   │
│ public void method(String... args)  │ def method(*args, **kwargs):        │
│                                     │     # args is tuple                 │
│                                     │     # kwargs is dict                │
│                                     │                                     │
│ // Lambda                           │ # Lambda                            │
│ (a, b) -> a + b                     │ lambda a, b: a + b                  │
└─────────────────────────────────────┴─────────────────────────────────────┘
"""
print(FUNCTIONS)

# Python function examples
def call_llm(
    messages: list,
    model: str = "gpt-4",
    temperature: float = 0.7,
    **kwargs
) -> dict:
    """
    Call an LLM API.
    
    Args:
        messages: List of message dicts
        model: Model name
        temperature: Sampling temperature
        **kwargs: Additional parameters
    
    Returns:
        Response dict
    """
    return {
        "model": model,
        "messages": messages,
        "params": {"temperature": temperature, **kwargs}
    }

# Usage
result = call_llm(
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100
)
print(f"Function result: {result}")

# Lambda (very common for sorting, filtering)
numbers = [3, 1, 4, 1, 5]
sorted_nums = sorted(numbers, key=lambda x: -x)  # Descending
print(f"Sorted descending: {sorted_nums}")

# =============================================================================
# 7. CLASSES & OOP
# =============================================================================

print("\n" + "=" * 70)
print("7. CLASSES & OOP")
print("=" * 70)

CLASSES = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│              JAVA                   │              PYTHON                 │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ public class Person {               │ class Person:                       │
│     private String name;            │     def __init__(self, name, age):  │
│     private int age;                │         self.name = name            │
│                                     │         self.age = age              │
│     public Person(String name,      │                                     │
│         int age) {                  │     def greet(self):                │
│         this.name = name;           │         return f"Hi, {self.name}"   │
│         this.age = age;             │                                     │
│     }                               │     def __str__(self):              │
│                                     │         return f"Person({self.name})"│
│     public String greet() {         │                                     │
│         return "Hi, " + name;       │     @staticmethod                   │
│     }                               │     def static_method():            │
│                                     │         return "static"             │
│     @Override                       │                                     │
│     public String toString() {      │     @classmethod                    │
│         return "Person(" + name;    │     def class_method(cls):          │
│     }                               │         return cls.__name__         │
│                                     │                                     │
│     public static void staticM() {} │                                     │
│ }                                   │                                     │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ // Inheritance                      │ # Inheritance                       │
│ public class Student extends Person │ class Student(Person):              │
│                                     │     def __init__(self, name, age,   │
│                                     │                  grade):            │
│                                     │         super().__init__(name, age) │
│                                     │         self.grade = grade          │
└─────────────────────────────────────┴─────────────────────────────────────┘
"""
print(CLASSES)

# Python class example
class LLMClient:
    """Simple LLM client class."""
    
    def __init__(self, api_key: str, model: str = "gpt-4"):
        self.api_key = api_key
        self.model = model
        self._request_count = 0  # "Private" by convention
    
    def chat(self, message: str) -> str:
        """Send a chat message."""
        self._request_count += 1
        return f"Response to: {message}"
    
    @property
    def request_count(self) -> int:
        """Get request count (like Java getter)."""
        return self._request_count
    
    def __repr__(self) -> str:
        return f"LLMClient(model={self.model})"

# Usage
client = LLMClient("api-key-123")
print(client.chat("Hello"))
print(f"Request count: {client.request_count}")

# =============================================================================
# 8. EXCEPTION HANDLING
# =============================================================================

print("\n" + "=" * 70)
print("8. EXCEPTION HANDLING")
print("=" * 70)

EXCEPTIONS = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│              JAVA                   │              PYTHON                 │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ try {                               │ try:                                │
│     riskyOperation();               │     risky_operation()               │
│ } catch (IOException e) {           │ except IOError as e:                │
│     handleIO(e);                    │     handle_io(e)                    │
│ } catch (Exception e) {             │ except Exception as e:              │
│     handleGeneral(e);               │     handle_general(e)               │
│ } finally {                         │ else:                               │
│     cleanup();                      │     # No exception occurred         │
│ }                                   │ finally:                            │
│                                     │     cleanup()                       │
│                                     │                                     │
│ // Throw exception                  │ # Raise exception                   │
│ throw new RuntimeException("msg");  │ raise RuntimeError("msg")           │
│                                     │                                     │
│ // Custom exception                 │ # Custom exception                  │
│ public class MyException            │ class MyException(Exception):       │
│     extends Exception {}            │     pass                            │
│                                     │                                     │
│ // Checked exceptions               │ # No checked exceptions!            │
│ void method() throws IOException    │ # Python doesn't have this          │
└─────────────────────────────────────┴─────────────────────────────────────┘

KEY DIFFERENCE: Python has NO checked exceptions!
- Java: Must declare or catch checked exceptions
- Python: All exceptions are "unchecked"
"""
print(EXCEPTIONS)

# Python exception handling
class APIError(Exception):
    """Custom API error."""
    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(message)

def call_api(url: str) -> dict:
    """Simulate API call with error handling."""
    try:
        # Simulate API call
        if "error" in url:
            raise APIError("API failed", status_code=500)
        return {"status": "success"}
    
    except APIError as e:
        print(f"API Error: {e.message} (status: {e.status_code})")
        raise
    
    except Exception as e:
        print(f"Unexpected error: {e}")
        raise
    
    finally:
        print("Cleanup completed")

try:
    result = call_api("https://api.example.com/data")
    print(f"Result: {result}")
except APIError:
    print("Handled API error")

# =============================================================================
# 9. KEY DIFFERENCES SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("9. KEY DIFFERENCES SUMMARY")
print("=" * 70)

SUMMARY = """
┌─────────────────────────────────────────────────────────────────────────────┐
│                         KEY DIFFERENCES SUMMARY                             │
├───────────────────┬─────────────────────┬───────────────────────────────────┤
│ Feature           │ Java                │ Python                            │
├───────────────────┼─────────────────────┼───────────────────────────────────┤
│ Typing            │ Static, required    │ Dynamic, optional hints           │
│ Compilation       │ Compiled to bytecode│ Interpreted                       │
│ Braces/Indent     │ {} for blocks       │ Indentation for blocks            │
│ Semicolons        │ Required            │ Not used                          │
│ Main method       │ Required            │ Not required                      │
│ Access modifiers  │ public/private/etc  │ Convention (_underscore)          │
│ Null              │ null                │ None                              │
│ Boolean           │ true/false          │ True/False (capital!)             │
│ String format     │ String.format()     │ f-strings                         │
│ Print             │ System.out.println()│ print()                           │
│ List iteration    │ for (T item : list) │ for item in list:                 │
│ Lambdas           │ (a, b) -> a + b     │ lambda a, b: a + b                │
│ Checked exceptions│ Yes                 │ No                                │
│ GIL               │ No (true threading) │ Yes (use multiprocessing)         │
│ Package manager   │ Maven/Gradle        │ pip                               │
└───────────────────┴─────────────────────┴───────────────────────────────────┘

MINDSET SHIFTS FOR GENAI:
1. Embrace dynamic typing (but use type hints!)
2. Prefer composition over inheritance
3. Use dictionaries everywhere (LLM APIs are all JSON/dicts)
4. f-strings for prompt formatting
5. List comprehensions for data processing
6. async/await for concurrent API calls
"""
print(SUMMARY)

print("\n" + "=" * 70)
print("✅ Java vs Python Comparison Complete!")
print("=" * 70)
