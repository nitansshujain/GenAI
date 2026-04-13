"""
Python Interview Questions & Answers
=====================================

Comprehensive Q&A for Python fundamentals - GenAI/ML Engineer interviews.
50+ questions covering all important topics.
"""

# =============================================================================
# SECTION 1: PYTHON BASICS
# =============================================================================

BASICS_QA = """
================================================================================
PYTHON BASICS - Interview Questions
================================================================================

Q1: What is Python and why is it popular for ML/AI?
--------------------------------------------------------------------------------
A: Python is a high-level, interpreted programming language known for:
   - Simple, readable syntax (easy to learn and maintain)
   - Rich ecosystem of ML/AI libraries (NumPy, PyTorch, TensorFlow)
   - Large community and extensive documentation
   - Cross-platform compatibility
   - Dynamic typing (flexible for rapid prototyping)
   - Strong integration with C/C++ for performance-critical code

   For ML/AI specifically:
   - Most ML frameworks are Python-first
   - Jupyter notebooks for experimentation
   - Easy data manipulation with Pandas
   - Visualization with Matplotlib/Seaborn

================================================================================

Q2: What is the difference between Python 2 and Python 3?
--------------------------------------------------------------------------------
A: Key differences:
   
   | Feature           | Python 2          | Python 3           |
   |-------------------|-------------------|---------------------|
   | Print             | print "hello"     | print("hello")     |
   | Division          | 5/2 = 2           | 5/2 = 2.5          |
   | Integer division  | N/A               | 5//2 = 2           |
   | Unicode           | ASCII by default  | Unicode by default |
   | Range             | range() → list    | range() → iterator |
   | Input             | raw_input()       | input()            |
   
   Python 2 is END OF LIFE since 2020. Always use Python 3!

================================================================================

Q3: What are Python's built-in data types?
--------------------------------------------------------------------------------
A: Python has several built-in data types:

   NUMERIC:
   - int: Integers (1, 42, -10)
   - float: Floating point (3.14, -0.001)
   - complex: Complex numbers (3+4j)
   
   SEQUENCE:
   - str: Strings ("hello")
   - list: Mutable ordered collection [1, 2, 3]
   - tuple: Immutable ordered collection (1, 2, 3)
   
   MAPPING:
   - dict: Key-value pairs {"a": 1, "b": 2}
   
   SET:
   - set: Unordered unique elements {1, 2, 3}
   - frozenset: Immutable set
   
   BOOLEAN:
   - bool: True or False
   
   NONE:
   - NoneType: None (null value)

================================================================================

Q4: What is the difference between list and tuple?
--------------------------------------------------------------------------------
A: 
   | Feature      | List               | Tuple              |
   |--------------|--------------------|--------------------|
   | Syntax       | [1, 2, 3]          | (1, 2, 3)          |
   | Mutable      | Yes (can modify)   | No (immutable)     |
   | Methods      | Many (append, etc) | Few (count, index) |
   | Performance  | Slightly slower    | Slightly faster    |
   | Memory       | More               | Less               |
   | Use as key   | No (unhashable)    | Yes (hashable)     |
   
   When to use:
   - List: When you need to modify the collection
   - Tuple: For fixed data, function returns, dict keys

   Example:
   ```python
   my_list = [1, 2, 3]
   my_list[0] = 10  # OK
   
   my_tuple = (1, 2, 3)
   # my_tuple[0] = 10  # ERROR! Tuples are immutable
   
   # Tuple as dict key
   locations = {(40.7, -74.0): "NYC"}  # OK
   # locations[[40.7, -74.0]] = "NYC"  # ERROR! Lists can't be keys
   ```

================================================================================

Q5: What is the difference between '==' and 'is'?
--------------------------------------------------------------------------------
A: - '==' checks VALUE equality (are the values the same?)
   - 'is' checks IDENTITY equality (same object in memory?)

   Example:
   ```python
   a = [1, 2, 3]
   b = [1, 2, 3]
   c = a
   
   print(a == b)  # True (same values)
   print(a is b)  # False (different objects)
   print(a is c)  # True (same object)
   
   # ALWAYS use 'is' for None checks
   if value is None:
       pass
   ```

   Why it matters:
   - Small integers (-5 to 256) are cached (interned)
   - Strings may be interned
   - Use 'is' only for None, True, False comparisons

================================================================================

Q6: What are *args and **kwargs?
--------------------------------------------------------------------------------
A: They allow functions to accept variable number of arguments.

   *args: Collects positional arguments into a TUPLE
   **kwargs: Collects keyword arguments into a DICTIONARY

   ```python
   def example(*args, **kwargs):
       print(f"args (tuple): {args}")
       print(f"kwargs (dict): {kwargs}")
   
   example(1, 2, 3, name="Alice", age=25)
   # args (tuple): (1, 2, 3)
   # kwargs (dict): {'name': 'Alice', 'age': 25}
   ```

   Order in function definition:
   1. Regular positional arguments
   2. *args
   3. Keyword-only arguments
   4. **kwargs

   ```python
   def func(a, b, *args, option=True, **kwargs):
       pass
   ```

================================================================================

Q7: What is a lambda function?
--------------------------------------------------------------------------------
A: Lambda is an anonymous (unnamed) function for simple operations.

   Syntax: lambda arguments: expression

   ```python
   # Regular function
   def square(x):
       return x ** 2
   
   # Lambda equivalent
   square = lambda x: x ** 2
   
   # Common uses:
   # 1. Sorting
   sorted(items, key=lambda x: x['score'])
   
   # 2. Map/Filter
   list(map(lambda x: x*2, [1,2,3]))  # [2, 4, 6]
   list(filter(lambda x: x>0, [-1,0,1,2]))  # [1, 2]
   ```

   Limitations:
   - Single expression only
   - No statements (no if/for blocks)
   - Can be hard to debug

================================================================================

Q8: What is list comprehension? Why use it?
--------------------------------------------------------------------------------
A: List comprehension is a concise way to create lists.

   Syntax: [expression for item in iterable if condition]

   ```python
   # Traditional loop
   squares = []
   for x in range(5):
       squares.append(x**2)
   
   # List comprehension
   squares = [x**2 for x in range(5)]
   
   # With condition
   evens = [x for x in range(10) if x % 2 == 0]
   
   # Nested
   matrix = [[i*j for j in range(3)] for i in range(3)]
   ```

   Benefits:
   - More readable (once familiar)
   - Usually faster than loops
   - Single expression

   When NOT to use:
   - Complex logic (use regular loop)
   - Side effects needed
   - Multiple statements per iteration

================================================================================

Q9: What is the difference between shallow copy and deep copy?
--------------------------------------------------------------------------------
A: 
   SHALLOW COPY: Copies the object, but nested objects are still shared.
   DEEP COPY: Copies everything recursively (completely independent).

   ```python
   import copy
   
   original = [[1, 2], [3, 4]]
   
   # Shallow copy
   shallow = copy.copy(original)
   shallow[0][0] = 99
   print(original)  # [[99, 2], [3, 4]] - Changed!
   
   # Deep copy
   original = [[1, 2], [3, 4]]
   deep = copy.deepcopy(original)
   deep[0][0] = 99
   print(original)  # [[1, 2], [3, 4]] - Unchanged!
   ```

   Ways to create shallow copies:
   - copy.copy(obj)
   - list.copy()
   - list[:]
   - list(original)
   - dict.copy()

================================================================================

Q10: What are decorators in Python?
--------------------------------------------------------------------------------
A: Decorators modify or extend function behavior without changing its code.

   ```python
   # Decorator definition
   def timer(func):
       def wrapper(*args, **kwargs):
           import time
           start = time.time()
           result = func(*args, **kwargs)
           print(f"{func.__name__} took {time.time()-start:.2f}s")
           return result
       return wrapper
   
   # Using decorator
   @timer
   def slow_function():
       import time
       time.sleep(1)
   
   slow_function()  # prints: slow_function took 1.00s
   ```

   Common decorators:
   - @staticmethod: No access to self or cls
   - @classmethod: Receives class as first argument
   - @property: Getter for computed attributes
   - @functools.wraps: Preserves function metadata

   Use cases:
   - Logging
   - Timing
   - Caching (@functools.lru_cache)
   - Authentication
   - Retry logic

================================================================================

Q11: What is a generator? How is it different from a list?
--------------------------------------------------------------------------------
A: Generator produces values on-demand (lazy evaluation) instead of 
   storing all values in memory.

   ```python
   # List - stores all values
   squares_list = [x**2 for x in range(1000000)]  # Uses lots of memory
   
   # Generator - produces values on demand
   squares_gen = (x**2 for x in range(1000000))  # Minimal memory
   
   # Generator function (uses yield)
   def count_up(n):
       i = 0
       while i < n:
           yield i
           i += 1
   
   for num in count_up(5):
       print(num)  # 0, 1, 2, 3, 4
   ```

   Key differences:
   | Feature         | List                | Generator           |
   |-----------------|---------------------|---------------------|
   | Memory          | All items in memory | One item at a time  |
   | Iteration       | Multiple times      | Once only           |
   | Length          | len() works         | No length           |
   | Indexing        | Supported           | Not supported       |
   
   Use generators for:
   - Large datasets
   - Infinite sequences
   - Data pipelines
   - Memory efficiency

================================================================================

Q12: What is the Global Interpreter Lock (GIL)?
--------------------------------------------------------------------------------
A: GIL is a mutex that allows only one thread to execute Python bytecode
   at a time, even on multi-core processors.

   Impact:
   - CPU-bound tasks don't benefit from threading
   - I/O-bound tasks still benefit from threading
   - Multi-processing bypasses GIL (separate processes)

   Solutions for CPU-bound work:
   1. Use multiprocessing (separate processes)
   2. Use NumPy/PyTorch (release GIL during C operations)
   3. Use Cython
   4. Use concurrent.futures.ProcessPoolExecutor

   ```python
   # Threading (good for I/O)
   from concurrent.futures import ThreadPoolExecutor
   with ThreadPoolExecutor(max_workers=4) as executor:
       results = executor.map(io_bound_func, data)
   
   # Multiprocessing (good for CPU)
   from concurrent.futures import ProcessPoolExecutor
   with ProcessPoolExecutor(max_workers=4) as executor:
       results = executor.map(cpu_bound_func, data)
   ```

================================================================================

Q13: What are Python's context managers?
--------------------------------------------------------------------------------
A: Context managers handle setup and cleanup using 'with' statement.

   ```python
   # File handling - auto closes
   with open('file.txt', 'r') as f:
       content = f.read()
   # File automatically closed here
   
   # Custom context manager (class)
   class Timer:
       def __enter__(self):
           self.start = time.time()
           return self
       
       def __exit__(self, *args):
           print(f"Elapsed: {time.time() - self.start:.2f}s")
   
   with Timer():
       do_something()
   
   # Custom context manager (decorator)
   from contextlib import contextmanager
   
   @contextmanager
   def timer():
       start = time.time()
       yield
       print(f"Elapsed: {time.time() - start:.2f}s")
   ```

   Benefits:
   - Automatic resource cleanup
   - Exception safe
   - Cleaner code

================================================================================

Q14: How does Python handle memory management?
--------------------------------------------------------------------------------
A: Python uses automatic memory management:

   1. REFERENCE COUNTING:
      - Each object tracks reference count
      - When count = 0, memory is freed
   
   2. GARBAGE COLLECTION:
      - Handles circular references
      - Runs periodically
      - Can be triggered manually: gc.collect()
   
   3. MEMORY POOLS:
      - Small objects use memory pools
      - Reduces fragmentation

   ```python
   import sys
   
   a = [1, 2, 3]
   print(sys.getrefcount(a))  # Reference count
   
   import gc
   gc.collect()  # Force garbage collection
   ```

   Tips:
   - Use 'del' to remove references early
   - Avoid circular references
   - Use weak references when appropriate
   - Profile memory with memory_profiler

================================================================================

Q15: What is duck typing in Python?
--------------------------------------------------------------------------------
A: "If it walks like a duck and quacks like a duck, it's a duck."

   Python doesn't check type, it checks behavior (methods/attributes).

   ```python
   class Duck:
       def quack(self):
           return "Quack!"
   
   class Person:
       def quack(self):
           return "I'm pretending to quack!"
   
   def make_it_quack(thing):
       # Doesn't check type, just calls method
       print(thing.quack())
   
   make_it_quack(Duck())    # Works: Quack!
   make_it_quack(Person())  # Works: I'm pretending to quack!
   ```

   In ML context:
   - Any object with __iter__ can be used in for loops
   - Any object with __len__ can use len()
   - DataLoader just needs to be iterable

================================================================================
"""

# =============================================================================
# SECTION 2: OBJECT-ORIENTED PROGRAMMING
# =============================================================================

OOP_QA = """
================================================================================
OBJECT-ORIENTED PROGRAMMING - Interview Questions
================================================================================

Q16: What are the four pillars of OOP?
--------------------------------------------------------------------------------
A: 
   1. ENCAPSULATION: Bundling data and methods together
      - Hide implementation details
      - Protect data integrity
      - Use _ prefix for private (convention)
   
   2. INHERITANCE: Creating new classes from existing ones
      - Reuse code
      - Establish is-a relationships
      - Override methods as needed
   
   3. POLYMORPHISM: Same interface, different implementations
      - Method overriding
      - Duck typing in Python
      - Same method name, different behavior
   
   4. ABSTRACTION: Hiding complex implementation
      - Abstract base classes
      - Focus on what, not how
      - Reduce complexity

================================================================================

Q17: What is the difference between class and instance variables?
--------------------------------------------------------------------------------
A: 
   CLASS VARIABLES: Shared by all instances
   INSTANCE VARIABLES: Unique to each instance

   ```python
   class Model:
       # Class variable - shared by all
       model_count = 0
       
       def __init__(self, name):
           # Instance variable - unique to each
           self.name = name
           Model.model_count += 1
   
   m1 = Model("GPT")
   m2 = Model("Claude")
   
   print(m1.name)  # GPT (instance)
   print(m2.name)  # Claude (instance)
   print(Model.model_count)  # 2 (class - shared)
   ```

================================================================================

Q18: What is __init__ vs __new__?
--------------------------------------------------------------------------------
A: 
   __new__: Creates the instance (constructor)
   __init__: Initializes the instance (initializer)

   ```python
   class MyClass:
       def __new__(cls, *args, **kwargs):
           print("Creating instance")
           instance = super().__new__(cls)
           return instance
       
       def __init__(self, value):
           print("Initializing instance")
           self.value = value
   
   obj = MyClass(10)
   # Output:
   # Creating instance
   # Initializing instance
   ```

   Use __new__ for:
   - Singleton pattern
   - Immutable objects
   - Custom metaclasses

================================================================================

Q19: What are magic methods (dunder methods)?
--------------------------------------------------------------------------------
A: Magic methods are special methods with double underscores that define
   behavior for built-in operations.

   ```python
   class Vector:
       def __init__(self, x, y):
           self.x = x
           self.y = y
       
       def __repr__(self):
           return f"Vector({self.x}, {self.y})"
       
       def __add__(self, other):
           return Vector(self.x + other.x, self.y + other.y)
       
       def __len__(self):
           return 2
       
       def __getitem__(self, index):
           return [self.x, self.y][index]
       
       def __eq__(self, other):
           return self.x == other.x and self.y == other.y
   
   v1 = Vector(1, 2)
   v2 = Vector(3, 4)
   print(v1 + v2)  # Vector(4, 6)
   print(len(v1))  # 2
   print(v1[0])    # 1
   ```

   Common magic methods:
   - __str__, __repr__: String representation
   - __add__, __sub__, __mul__: Arithmetic
   - __eq__, __lt__, __gt__: Comparison
   - __len__, __getitem__: Container behavior
   - __call__: Make object callable
   - __iter__, __next__: Iteration

================================================================================

Q20: What is the @property decorator?
--------------------------------------------------------------------------------
A: @property creates getter/setter methods that look like attributes.

   ```python
   class Temperature:
       def __init__(self, celsius):
           self._celsius = celsius
       
       @property
       def celsius(self):
           return self._celsius
       
       @celsius.setter
       def celsius(self, value):
           if value < -273.15:
               raise ValueError("Below absolute zero!")
           self._celsius = value
       
       @property
       def fahrenheit(self):
           return self._celsius * 9/5 + 32
   
   t = Temperature(25)
   print(t.celsius)     # 25 (uses getter)
   t.celsius = 30       # Uses setter
   print(t.fahrenheit)  # 86 (computed property)
   ```

   Benefits:
   - Encapsulation with clean syntax
   - Validation in setters
   - Computed properties
   - Backward compatible API changes

================================================================================

Q21: What is multiple inheritance? What is the MRO?
--------------------------------------------------------------------------------
A: Multiple inheritance: A class inheriting from multiple parent classes.
   MRO (Method Resolution Order): Order Python searches for methods.

   ```python
   class A:
       def method(self):
           return "A"
   
   class B(A):
       def method(self):
           return "B"
   
   class C(A):
       def method(self):
           return "C"
   
   class D(B, C):
       pass
   
   d = D()
   print(d.method())  # "B" - follows MRO
   print(D.__mro__)   # (D, B, C, A, object)
   ```

   MRO uses C3 linearization algorithm:
   - Children before parents
   - Respects order in class definition
   - Prevents diamond problem ambiguity

   Best practice: Prefer composition over multiple inheritance.

================================================================================

Q22: What is an abstract base class?
--------------------------------------------------------------------------------
A: ABC defines interface that subclasses must implement.

   ```python
   from abc import ABC, abstractmethod
   
   class Model(ABC):
       @abstractmethod
       def train(self, data):
           '''Must be implemented by subclasses'''
           pass
       
       @abstractmethod
       def predict(self, x):
           '''Must be implemented by subclasses'''
           pass
       
       def save(self, path):
           '''Optional - has default implementation'''
           print(f"Saving to {path}")
   
   class LinearModel(Model):
       def train(self, data):
           print("Training linear model")
       
       def predict(self, x):
           return x * 2
   
   # model = Model()  # ERROR! Can't instantiate ABC
   model = LinearModel()  # OK
   ```

   Use ABCs to:
   - Define interfaces
   - Enforce implementation
   - Document expected behavior

================================================================================
"""

# =============================================================================
# SECTION 3: DATA STRUCTURES & ALGORITHMS
# =============================================================================

DSA_QA = """
================================================================================
DATA STRUCTURES & ALGORITHMS - Interview Questions
================================================================================

Q23: What is the time complexity of common operations?
--------------------------------------------------------------------------------
A: 
   LIST:
   - Access by index: O(1)
   - Append: O(1) amortized
   - Insert at beginning: O(n)
   - Search (unsorted): O(n)
   - Sort: O(n log n)
   
   DICTIONARY:
   - Get/Set: O(1) average, O(n) worst
   - Delete: O(1) average
   - Iterate: O(n)
   
   SET:
   - Add/Remove/Check: O(1) average
   - Union/Intersection: O(n)
   
   STRING:
   - Concatenation: O(n) per concat
   - Slice: O(k) where k is slice length
   - Use ''.join() for multiple concats: O(n)

================================================================================

Q24: How are Python dictionaries implemented?
--------------------------------------------------------------------------------
A: Python dicts use hash tables.

   Process:
   1. Compute hash of key: hash(key)
   2. Use hash to find bucket index
   3. Handle collisions with open addressing
   
   ```python
   # Hash example
   print(hash("hello"))  # Large integer
   print(hash(42))       # 42 (ints hash to themselves if small)
   
   # Why some things can't be keys
   # Lists are unhashable (mutable)
   # {[1,2]: "value"}  # ERROR!
   
   # Tuples are hashable (immutable)
   {(1,2): "value"}  # OK
   ```

   Since Python 3.7: Dicts maintain insertion order.

================================================================================

Q25: What is the difference between sort() and sorted()?
--------------------------------------------------------------------------------
A: 
   sort(): In-place, modifies original, returns None
   sorted(): Creates new list, original unchanged

   ```python
   numbers = [3, 1, 4, 1, 5]
   
   # sort() - modifies in place
   numbers.sort()
   print(numbers)  # [1, 1, 3, 4, 5]
   
   # sorted() - returns new list
   numbers = [3, 1, 4, 1, 5]
   sorted_nums = sorted(numbers)
   print(numbers)      # [3, 1, 4, 1, 5] (unchanged)
   print(sorted_nums)  # [1, 1, 3, 4, 5] (new list)
   
   # With key function
   words = ["banana", "pie", "apple"]
   sorted(words, key=len)  # ['pie', 'apple', 'banana']
   sorted(words, key=str.lower)  # Case-insensitive
   
   # Reverse
   sorted(numbers, reverse=True)  # [5, 4, 3, 1, 1]
   ```

================================================================================

Q26: How would you find duplicates in a list?
--------------------------------------------------------------------------------
A: Multiple approaches:

   ```python
   items = [1, 2, 2, 3, 3, 3, 4]
   
   # Method 1: Using set
   duplicates = set(x for x in items if items.count(x) > 1)
   # Slow for large lists: O(n²)
   
   # Method 2: Using Counter
   from collections import Counter
   counts = Counter(items)
   duplicates = [item for item, count in counts.items() if count > 1]
   # O(n)
   
   # Method 3: Single pass
   seen = set()
   duplicates = set()
   for item in items:
       if item in seen:
           duplicates.add(item)
       seen.add(item)
   # O(n)
   ```

================================================================================

Q27: How do you reverse a string/list?
--------------------------------------------------------------------------------
A: Multiple methods:

   ```python
   # String
   s = "hello"
   
   reversed_s = s[::-1]  # "olleh" - slicing
   reversed_s = ''.join(reversed(s))  # using reversed()
   
   # List
   lst = [1, 2, 3, 4, 5]
   
   reversed_lst = lst[::-1]  # Creates new list
   lst.reverse()  # In-place modification
   reversed_lst = list(reversed(lst))  # Using reversed()
   ```

================================================================================

Q28: What is collections module? Name important classes.
--------------------------------------------------------------------------------
A: collections provides specialized container types:

   ```python
   from collections import (
       Counter,      # Count elements
       defaultdict,  # Dict with default values
       deque,        # Double-ended queue
       namedtuple,   # Tuple with named fields
       OrderedDict,  # Dict maintaining order (legacy)
   )
   
   # Counter
   counts = Counter(['a', 'b', 'a', 'c', 'a'])
   print(counts)  # Counter({'a': 3, 'b': 1, 'c': 1})
   print(counts.most_common(2))  # [('a', 3), ('b', 1)]
   
   # defaultdict
   dd = defaultdict(list)
   dd['key'].append(1)  # No KeyError!
   
   # deque (O(1) for both ends)
   dq = deque([1, 2, 3])
   dq.appendleft(0)  # [0, 1, 2, 3]
   dq.pop()  # 3
   
   # namedtuple
   Point = namedtuple('Point', ['x', 'y'])
   p = Point(10, 20)
   print(p.x, p.y)  # 10 20
   ```

================================================================================
"""

# =============================================================================
# SECTION 4: ERROR HANDLING & BEST PRACTICES
# =============================================================================

ERROR_QA = """
================================================================================
ERROR HANDLING & BEST PRACTICES - Interview Questions
================================================================================

Q29: How does exception handling work in Python?
--------------------------------------------------------------------------------
A: Use try/except/else/finally blocks:

   ```python
   try:
       # Code that might raise exception
       result = risky_operation()
   except ValueError as e:
       # Handle specific exception
       print(f"Value error: {e}")
   except (TypeError, KeyError):
       # Handle multiple exception types
       print("Type or Key error")
   except Exception as e:
       # Handle any other exception
       print(f"Unexpected error: {e}")
   else:
       # Runs if NO exception occurred
       print("Success!")
   finally:
       # ALWAYS runs (cleanup)
       cleanup()
   ```

   Best practices:
   - Catch specific exceptions, not bare except
   - Don't silently ignore exceptions
   - Use finally for cleanup
   - Create custom exceptions for your domain

================================================================================

Q30: How do you create custom exceptions?
--------------------------------------------------------------------------------
A: Inherit from Exception or its subclasses:

   ```python
   class ModelError(Exception):
       '''Base exception for model errors'''
       pass
   
   class ModelNotTrainedError(ModelError):
       '''Raised when using untrained model'''
       pass
   
   class InvalidInputError(ModelError):
       '''Raised for invalid input data'''
       def __init__(self, input_shape, expected_shape):
           self.input_shape = input_shape
           self.expected_shape = expected_shape
           super().__init__(
               f"Expected shape {expected_shape}, got {input_shape}"
           )
   
   # Usage
   raise ModelNotTrainedError("Train the model first!")
   raise InvalidInputError((10, 5), (10, 3))
   ```

================================================================================

Q31: What is PEP 8 and why is it important?
--------------------------------------------------------------------------------
A: PEP 8 is Python's official style guide.

   Key rules:
   - 4 spaces for indentation (not tabs)
   - Max 79 characters per line
   - snake_case for functions/variables
   - PascalCase for classes
   - UPPER_CASE for constants
   - Two blank lines before top-level definitions
   - One blank line between methods
   - Imports at top, grouped (stdlib, third-party, local)
   
   ```python
   # Good
   def calculate_accuracy(predictions, labels):
       correct = sum(p == l for p, l in zip(predictions, labels))
       return correct / len(labels)
   
   # Bad
   def CalculateAccuracy(Predictions,Labels):
     Correct=sum(p==l for p,l in zip(Predictions,Labels))
     return Correct/len(Labels)
   ```

   Tools: black (formatter), flake8 (linter), pylint

================================================================================

Q32: What are type hints? Why use them?
--------------------------------------------------------------------------------
A: Type hints annotate expected types (Python 3.5+):

   ```python
   def greet(name: str) -> str:
       return f"Hello, {name}!"
   
   def process_data(
       data: list[dict[str, int]],
       threshold: float = 0.5
   ) -> tuple[list[int], int]:
       results = [d['value'] for d in data if d['score'] > threshold]
       return results, len(results)
   
   # Complex types
   from typing import Optional, Union, Callable
   
   def find_user(id: int) -> Optional[dict]:
       '''Returns user dict or None'''
       pass
   
   def process(value: Union[int, str]) -> str:
       '''Accepts int or str'''
       pass
   
   def apply(func: Callable[[int], int], x: int) -> int:
       '''Takes a function as argument'''
       return func(x)
   ```

   Benefits:
   - Self-documenting code
   - IDE autocomplete
   - Static analysis (mypy)
   - Better error messages

================================================================================

Q33: What is the difference between @staticmethod and @classmethod?
--------------------------------------------------------------------------------
A: 
   @staticmethod: No access to instance (self) or class (cls)
   @classmethod: Receives class (cls) as first argument

   ```python
   class Model:
       models_created = 0
       
       def __init__(self, name):
           self.name = name
           Model.models_created += 1
       
       def predict(self, x):
           '''Instance method - has access to self'''
           return f"{self.name} predicts {x}"
       
       @classmethod
       def from_config(cls, config):
           '''Class method - has access to cls'''
           return cls(config['name'])
       
       @classmethod
       def get_count(cls):
           return cls.models_created
       
       @staticmethod
       def validate_input(x):
           '''Static method - no access to self or cls'''
           return x is not None
   
   # Usage
   m = Model("GPT")
   m = Model.from_config({'name': 'GPT'})  # Alternative constructor
   Model.validate_input(data)  # Utility function
   ```

================================================================================

Q34: How do you handle file operations safely?
--------------------------------------------------------------------------------
A: Use context managers (with statement):

   ```python
   # Good - automatically closes file
   with open('data.txt', 'r') as f:
       content = f.read()
   
   # Good - handle potential errors
   try:
       with open('data.txt', 'r') as f:
           content = f.read()
   except FileNotFoundError:
       print("File not found!")
   except PermissionError:
       print("Permission denied!")
   
   # Reading large files
   with open('large_file.txt', 'r') as f:
       for line in f:  # Memory efficient
           process(line)
   
   # JSON
   import json
   with open('config.json', 'r') as f:
       config = json.load(f)
   
   with open('output.json', 'w') as f:
       json.dump(data, f, indent=2)
   ```

================================================================================

Q35: What are Python's naming conventions?
--------------------------------------------------------------------------------
A: 
   | Type               | Convention         | Example               |
   |--------------------|--------------------|-----------------------|
   | Variable           | snake_case         | user_name             |
   | Function           | snake_case         | calculate_loss        |
   | Class              | PascalCase         | NeuralNetwork         |
   | Constant           | UPPER_SNAKE_CASE   | MAX_EPOCHS            |
   | Module             | snake_case         | data_loader.py        |
   | Package            | snake_case         | my_package            |
   | Protected          | _single_underscore | _internal_method      |
   | Private (mangling) | __double_underscore| __private_attr        |
   | Magic methods      | __dunder__         | __init__              |

================================================================================
"""

# =============================================================================
# SECTION 5: ADVANCED TOPICS
# =============================================================================

ADVANCED_QA = """
================================================================================
ADVANCED PYTHON - Interview Questions
================================================================================

Q36: What is a metaclass?
--------------------------------------------------------------------------------
A: A metaclass is a "class of a class" - it defines how classes behave.

   ```python
   # All classes are instances of type
   print(type(int))      # <class 'type'>
   print(type(str))      # <class 'type'>
   
   # Custom metaclass
   class Singleton(type):
       _instances = {}
       
       def __call__(cls, *args, **kwargs):
           if cls not in cls._instances:
               cls._instances[cls] = super().__call__(*args, **kwargs)
           return cls._instances[cls]
   
   class Database(metaclass=Singleton):
       pass
   
   db1 = Database()
   db2 = Database()
   print(db1 is db2)  # True - same instance
   ```

   Use cases:
   - Singleton pattern
   - Registration of classes
   - Automatic method decoration
   - ORM field definitions

================================================================================

Q37: What is monkey patching?
--------------------------------------------------------------------------------
A: Modifying classes or modules at runtime.

   ```python
   # Original class
   class Calculator:
       def add(self, a, b):
           return a + b
   
   # Monkey patching - add new method at runtime
   def multiply(self, a, b):
       return a * b
   
   Calculator.multiply = multiply
   
   calc = Calculator()
   print(calc.multiply(3, 4))  # 12
   
   # Patching for testing
   import some_module
   
   def mock_api_call():
       return {"status": "success"}
   
   some_module.api_call = mock_api_call  # Replace with mock
   ```

   Caution: Can make code hard to debug. Prefer proper design.

================================================================================

Q38: What is the difference between process and thread?
--------------------------------------------------------------------------------
A: 
   PROCESS:
   - Separate memory space
   - Heavier to create
   - True parallelism (bypasses GIL)
   - Good for CPU-bound tasks
   
   THREAD:
   - Shared memory space
   - Lighter to create
   - Limited by GIL for CPU-bound
   - Good for I/O-bound tasks
   
   ```python
   from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
   
   # For I/O-bound (network, file operations)
   with ThreadPoolExecutor(max_workers=10) as executor:
       results = list(executor.map(download_file, urls))
   
   # For CPU-bound (calculations)
   with ProcessPoolExecutor(max_workers=4) as executor:
       results = list(executor.map(heavy_computation, data))
   ```

================================================================================

Q39: What is asyncio? When should you use it?
--------------------------------------------------------------------------------
A: asyncio enables asynchronous I/O operations using async/await.

   ```python
   import asyncio
   import aiohttp
   
   async def fetch_url(session, url):
       async with session.get(url) as response:
           return await response.text()
   
   async def main():
       urls = ['http://example1.com', 'http://example2.com']
       
       async with aiohttp.ClientSession() as session:
           tasks = [fetch_url(session, url) for url in urls]
           results = await asyncio.gather(*tasks)
       
       return results
   
   # Run
   results = asyncio.run(main())
   ```

   Use asyncio for:
   - Many concurrent I/O operations
   - Web servers (FastAPI, aiohttp)
   - Database queries
   - API calls
   
   Don't use for:
   - CPU-bound tasks (use multiprocessing)
   - Simple scripts (overkill)

================================================================================

Q40: What is the walrus operator (:=)?
--------------------------------------------------------------------------------
A: Assignment expression (Python 3.8+) - assigns and returns value.

   ```python
   # Without walrus
   line = input()
   while line != "quit":
       process(line)
       line = input()
   
   # With walrus
   while (line := input()) != "quit":
       process(line)
   
   # In list comprehension
   results = [y for x in data if (y := expensive_func(x)) > 0]
   
   # In conditionals
   if (match := pattern.search(text)):
       print(match.group())
   ```

================================================================================

Q41: How do you profile Python code?
--------------------------------------------------------------------------------
A: Multiple profiling tools:

   ```python
   # 1. timeit - for small code snippets
   import timeit
   timeit.timeit('"-".join(str(n) for n in range(100))', number=10000)
   
   # 2. cProfile - for function-level profiling
   import cProfile
   cProfile.run('my_function()')
   
   # 3. line_profiler - line by line
   # pip install line_profiler
   # @profile decorator, then run: kernprof -l script.py
   
   # 4. memory_profiler - memory usage
   # pip install memory_profiler
   from memory_profiler import profile
   
   @profile
   def my_func():
       large_list = [i for i in range(1000000)]
       return sum(large_list)
   
   # 5. Simple timing
   import time
   start = time.time()
   result = my_function()
   print(f"Took {time.time() - start:.2f}s")
   ```

================================================================================

Q42: What are slots in Python classes?
--------------------------------------------------------------------------------
A: __slots__ restricts attributes and saves memory.

   ```python
   # Without slots - each instance has __dict__
   class RegularClass:
       def __init__(self, x, y):
           self.x = x
           self.y = y
   
   # With slots - no __dict__, fixed attributes
   class SlottedClass:
       __slots__ = ['x', 'y']
       
       def __init__(self, x, y):
           self.x = x
           self.y = y
   
   # Memory comparison
   import sys
   regular = RegularClass(1, 2)
   slotted = SlottedClass(1, 2)
   
   print(sys.getsizeof(regular.__dict__))  # ~104 bytes
   # slotted has no __dict__
   
   # Limitation: can't add new attributes
   slotted.z = 3  # AttributeError!
   ```

   Use __slots__ when:
   - Creating many instances (millions)
   - Memory is constrained
   - Fixed set of attributes

================================================================================

Q43: What is the difference between __str__ and __repr__?
--------------------------------------------------------------------------------
A: 
   __str__: Human-readable, used by print() and str()
   __repr__: Unambiguous, used by repr() and in debugger

   ```python
   class Point:
       def __init__(self, x, y):
           self.x = x
           self.y = y
       
       def __str__(self):
           return f"Point at ({self.x}, {self.y})"
       
       def __repr__(self):
           return f"Point({self.x}, {self.y})"
   
   p = Point(3, 4)
   print(str(p))   # Point at (3, 4)
   print(repr(p))  # Point(3, 4)
   print(p)        # Uses __str__, falls back to __repr__
   print([p])      # Uses __repr__ for elements: [Point(3, 4)]
   ```

   Rule of thumb:
   - __repr__: Should ideally be valid Python to recreate object
   - __str__: Nice display for users
   - Always implement __repr__ at minimum

================================================================================

Q44: How do you implement iteration in a custom class?
--------------------------------------------------------------------------------
A: Implement __iter__ and __next__ methods:

   ```python
   class Countdown:
       def __init__(self, start):
           self.start = start
       
       def __iter__(self):
           self.current = self.start
           return self
       
       def __next__(self):
           if self.current <= 0:
               raise StopIteration
           self.current -= 1
           return self.current + 1
   
   for num in Countdown(5):
       print(num)  # 5, 4, 3, 2, 1
   
   # Or use a generator (simpler)
   class CountdownGen:
       def __init__(self, start):
           self.start = start
       
       def __iter__(self):
           current = self.start
           while current > 0:
               yield current
               current -= 1
   ```

================================================================================

Q45: What is functools.lru_cache?
--------------------------------------------------------------------------------
A: Memoization decorator that caches function results.

   ```python
   from functools import lru_cache
   
   @lru_cache(maxsize=128)
   def fibonacci(n):
       if n < 2:
           return n
       return fibonacci(n-1) + fibonacci(n-2)
   
   # Without cache: O(2^n)
   # With cache: O(n)
   
   print(fibonacci(100))  # Instant!
   
   # Check cache stats
   print(fibonacci.cache_info())
   # CacheInfo(hits=98, misses=101, maxsize=128, currsize=101)
   
   # Clear cache
   fibonacci.cache_clear()
   
   # Python 3.9+: @cache (unlimited size)
   from functools import cache
   
   @cache
   def expensive_function(x):
       return compute(x)
   ```

   Note: Arguments must be hashable (no lists/dicts).

================================================================================
"""

# =============================================================================
# PRINT ALL QUESTIONS
# =============================================================================

def print_all():
    """Print all interview Q&A."""
    print(BASICS_QA)
    print(OOP_QA)
    print(DSA_QA)
    print(ERROR_QA)
    print(ADVANCED_QA)


if __name__ == "__main__":
    print("=" * 80)
    print("PYTHON INTERVIEW QUESTIONS & ANSWERS")
    print("=" * 80)
    print("""
    This file contains 45 Python interview questions organized by topic:
    
    1. Python Basics (Q1-Q15)
    2. Object-Oriented Programming (Q16-Q22)
    3. Data Structures & Algorithms (Q23-Q28)
    4. Error Handling & Best Practices (Q29-Q35)
    5. Advanced Topics (Q36-Q45)
    
    Run with: python interview_questions.py
    
    To print all questions, call: print_all()
    """)
    
    # Uncomment to print all:
    # print_all()
