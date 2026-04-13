"""
🧪 TESTING: JUnit vs Pytest
============================

Complete comparison for Java developers transitioning to Python testing.
Your testing skills transfer directly!
"""

print("=" * 70)
print("🧪 TESTING: JUnit vs Pytest")
print("=" * 70)

# =============================================================================
# 1. TEST STRUCTURE COMPARISON
# =============================================================================

print("\n" + "=" * 70)
print("1. TEST STRUCTURE COMPARISON")
print("=" * 70)

STRUCTURE = """
================================================================================
BASIC TEST STRUCTURE
================================================================================

JUNIT (Java):
```java
import org.junit.jupiter.api.*;
import static org.junit.jupiter.api.Assertions.*;

class CalculatorTest {
    
    private Calculator calculator;
    
    @BeforeEach
    void setUp() {
        calculator = new Calculator();
    }
    
    @Test
    void testAdd() {
        assertEquals(4, calculator.add(2, 2));
    }
    
    @Test
    void testDivide() {
        assertThrows(ArithmeticException.class, () -> {
            calculator.divide(1, 0);
        });
    }
    
    @AfterEach
    void tearDown() {
        calculator = null;
    }
}
```

PYTEST (Python):
```python
import pytest
from calculator import Calculator

class TestCalculator:
    
    @pytest.fixture(autouse=True)
    def setup(self):
        self.calculator = Calculator()
    
    def test_add(self):
        assert self.calculator.add(2, 2) == 4
    
    def test_divide_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            self.calculator.divide(1, 0)
```

Or simpler (no class needed!):
```python
import pytest
from calculator import Calculator

@pytest.fixture
def calculator():
    return Calculator()

def test_add(calculator):
    assert calculator.add(2, 2) == 4

def test_divide_by_zero(calculator):
    with pytest.raises(ZeroDivisionError):
        calculator.divide(1, 0)
```
"""
print(STRUCTURE)

# =============================================================================
# 2. ASSERTIONS
# =============================================================================

print("\n" + "=" * 70)
print("2. ASSERTIONS COMPARISON")
print("=" * 70)

ASSERTIONS = """
================================================================================
ASSERTIONS: JUnit vs Pytest
================================================================================

┌─────────────────────────────────────┬─────────────────────────────────────┐
│ JUnit                               │ Pytest                              │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ assertEquals(4, actual)             │ assert actual == 4                  │
│ assertNotEquals(5, actual)          │ assert actual != 5                  │
│ assertTrue(condition)               │ assert condition                    │
│ assertFalse(condition)              │ assert not condition                │
│ assertNull(obj)                     │ assert obj is None                  │
│ assertNotNull(obj)                  │ assert obj is not None              │
│ assertSame(expected, actual)        │ assert expected is actual           │
│ assertArrayEquals(arr1, arr2)       │ assert arr1 == arr2                 │
│ assertThrows(Exc.class, () -> ...)  │ with pytest.raises(Exc): ...        │
│ assertTimeout(Duration.ofSec(1)...) │ # Use pytest-timeout plugin         │
│ assertAll(...)                      │ # Multiple asserts automatically    │
└─────────────────────────────────────┴─────────────────────────────────────┘

PYTEST MAGIC: Detailed assertion introspection!
"""
print(ASSERTIONS)

PYTEST_ASSERTIONS = '''
import pytest
import math

# =================== Basic Assertions ===================

def test_basic_assertions():
    # Equality
    assert 2 + 2 == 4
    
    # Not equal
    assert 2 + 2 != 5
    
    # Boolean
    assert True
    assert not False
    
    # None
    result = None
    assert result is None
    
    # In collection
    assert "a" in ["a", "b", "c"]
    
    # String contains
    assert "hello" in "hello world"

# =================== Approximate Comparison (Floats) ===================

def test_float_comparison():
    # JUnit: assertEquals(expected, actual, delta)
    # Pytest: pytest.approx()
    
    result = 0.1 + 0.2
    assert result == pytest.approx(0.3)
    
    # With tolerance
    assert result == pytest.approx(0.3, rel=1e-9)
    assert result == pytest.approx(0.3, abs=1e-9)

# =================== Exception Testing ===================

def test_exceptions():
    # Basic exception check
    with pytest.raises(ZeroDivisionError):
        1 / 0
    
    # Check exception message
    with pytest.raises(ValueError, match="invalid literal"):
        int("not a number")
    
    # Access exception info
    with pytest.raises(ValueError) as exc_info:
        int("not a number")
    
    assert "invalid literal" in str(exc_info.value)

# =================== Collection Assertions ===================

def test_collections():
    list1 = [1, 2, 3]
    list2 = [1, 2, 3]
    
    # Equal (not same object)
    assert list1 == list2
    
    # Same object
    list3 = list1
    assert list3 is list1
    
    # Length
    assert len(list1) == 3
    
    # All elements match condition
    assert all(x > 0 for x in list1)
    
    # Any element matches
    assert any(x == 2 for x in list1)
'''
print(PYTEST_ASSERTIONS)

# =============================================================================
# 3. FIXTURES (setUp/tearDown)
# =============================================================================

print("\n" + "=" * 70)
print("3. FIXTURES (Setup/Teardown)")
print("=" * 70)

FIXTURES = """
================================================================================
FIXTURES: @Before/@After → @pytest.fixture
================================================================================

JUNIT:
```java
@BeforeAll static void beforeAll() { }    // Once before all tests
@BeforeEach void setUp() { }              // Before each test
@AfterEach void tearDown() { }            // After each test
@AfterAll static void afterAll() { }      // Once after all tests
```

PYTEST:
```python
@pytest.fixture(scope="session")    # Once per test session
@pytest.fixture(scope="module")     # Once per module
@pytest.fixture(scope="class")      # Once per class
@pytest.fixture(scope="function")   # Before each test (default)
```
"""
print(FIXTURES)

FIXTURE_CODE = '''
import pytest

# =================== Basic Fixture ===================

@pytest.fixture
def sample_data():
    """This is like @BeforeEach."""
    return {"name": "test", "value": 42}

def test_using_fixture(sample_data):
    # sample_data is injected automatically!
    assert sample_data["value"] == 42

# =================== Setup and Teardown ===================

@pytest.fixture
def database_connection():
    """Setup and teardown in one fixture."""
    # Setup (before test)
    conn = connect_to_db()
    
    yield conn  # This is where test runs
    
    # Teardown (after test)
    conn.close()

def test_database(database_connection):
    # Connection is ready
    result = database_connection.query("SELECT 1")
    assert result is not None
    # Connection closes automatically after test

# =================== Scoped Fixtures ===================

@pytest.fixture(scope="session")
def expensive_resource():
    """Created once for entire test session."""
    print("Creating expensive resource...")
    resource = create_expensive_thing()
    yield resource
    print("Cleaning up expensive resource...")
    resource.cleanup()

@pytest.fixture(scope="module")
def module_data():
    """Created once per test module (file)."""
    return load_test_data()

# =================== Fixture Dependencies ===================

@pytest.fixture
def user():
    return User(name="John")

@pytest.fixture
def authenticated_user(user):
    """Fixture that depends on another fixture."""
    user.authenticate()
    return user

def test_auth_user(authenticated_user):
    assert authenticated_user.is_authenticated

# =================== Parametrized Fixtures ===================

@pytest.fixture(params=[
    {"db": "postgres"},
    {"db": "mysql"},
    {"db": "sqlite"}
])
def db_config(request):
    """Test runs 3 times with different configs."""
    return request.param

def test_database_compatibility(db_config):
    # This test runs 3 times!
    print(f"Testing with {db_config['db']}")
'''
print(FIXTURE_CODE)

# =============================================================================
# 4. PARAMETRIZED TESTS
# =============================================================================

print("\n" + "=" * 70)
print("4. PARAMETRIZED TESTS")
print("=" * 70)

PARAMS = """
================================================================================
PARAMETRIZED TESTS: @ParameterizedTest → @pytest.mark.parametrize
================================================================================

JUNIT:
```java
@ParameterizedTest
@ValueSource(ints = {1, 2, 3})
void testWithValues(int value) {
    assertTrue(value > 0);
}

@ParameterizedTest
@CsvSource({"1, 2, 3", "4, 5, 9"})
void testAdd(int a, int b, int expected) {
    assertEquals(expected, calculator.add(a, b));
}
```

PYTEST:
```python
@pytest.mark.parametrize("value", [1, 2, 3])
def test_with_values(value):
    assert value > 0

@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (4, 5, 9),
])
def test_add(a, b, expected):
    assert calculator.add(a, b) == expected
```
"""
print(PARAMS)

PARAM_CODE = '''
import pytest

# =================== Single Parameter ===================

@pytest.mark.parametrize("number", [1, 2, 3, 4, 5])
def test_is_positive(number):
    assert number > 0

# =================== Multiple Parameters ===================

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (5, 5, 10),
    (-1, 1, 0),
    (0, 0, 0),
])
def test_addition(a, b, expected):
    assert a + b == expected

# =================== With IDs for Clarity ===================

@pytest.mark.parametrize("input_str, expected", [
    pytest.param("hello", 5, id="simple_word"),
    pytest.param("", 0, id="empty_string"),
    pytest.param("Hello World", 11, id="with_space"),
])
def test_string_length(input_str, expected):
    assert len(input_str) == expected

# =================== Combining Parameters ===================

@pytest.mark.parametrize("x", [1, 2])
@pytest.mark.parametrize("y", [10, 20])
def test_multiply(x, y):
    # Runs 4 times: (1,10), (1,20), (2,10), (2,20)
    result = x * y
    assert result == x * y

# =================== Exception Parameters ===================

@pytest.mark.parametrize("input_val, exception", [
    ("not_a_number", ValueError),
    (None, TypeError),
])
def test_invalid_input(input_val, exception):
    with pytest.raises(exception):
        int(input_val)
'''
print(PARAM_CODE)

# =============================================================================
# 5. MOCKING
# =============================================================================

print("\n" + "=" * 70)
print("5. MOCKING")
print("=" * 70)

MOCKING = """
================================================================================
MOCKING: Mockito → unittest.mock / pytest-mock
================================================================================

JUNIT + Mockito:
```java
@Mock
private UserRepository repository;

@InjectMocks
private UserService service;

@Test
void testGetUser() {
    when(repository.findById(1L)).thenReturn(new User("John"));
    
    User user = service.getUser(1L);
    
    assertEquals("John", user.getName());
    verify(repository).findById(1L);
}
```

PYTEST:
```python
from unittest.mock import Mock, patch

def test_get_user(mocker):
    mock_repo = mocker.Mock()
    mock_repo.find_by_id.return_value = User("John")
    
    service = UserService(mock_repo)
    user = service.get_user(1)
    
    assert user.name == "John"
    mock_repo.find_by_id.assert_called_once_with(1)
```
"""
print(MOCKING)

MOCK_CODE = '''
import pytest
from unittest.mock import Mock, patch, MagicMock

# =================== Basic Mock ===================

def test_basic_mock():
    # Create mock object
    mock_api = Mock()
    
    # Define return value
    mock_api.get_data.return_value = {"status": "ok"}
    
    # Use mock
    result = mock_api.get_data()
    assert result["status"] == "ok"
    
    # Verify call
    mock_api.get_data.assert_called_once()

# =================== Patching (Mockito's @Mock equivalent) ===================

# Original function in module
# external_api.py:
# def fetch_data():
#     return requests.get("http://api.example.com").json()

@patch("external_api.requests.get")
def test_with_patch(mock_get):
    # Configure mock
    mock_get.return_value.json.return_value = {"data": "test"}
    
    # Call function under test
    from external_api import fetch_data
    result = fetch_data()
    
    assert result["data"] == "test"
    mock_get.assert_called_once()

# =================== pytest-mock (Recommended) ===================

def test_with_mocker(mocker):
    """Using pytest-mock plugin (cleaner syntax)."""
    
    # Patch
    mock_get = mocker.patch("requests.get")
    mock_get.return_value.json.return_value = {"status": "ok"}
    
    # Test
    import requests
    result = requests.get("http://example.com").json()
    
    assert result["status"] == "ok"

# =================== Side Effects ===================

def test_side_effects():
    mock = Mock()
    
    # Return different values on each call
    mock.method.side_effect = [1, 2, 3]
    
    assert mock.method() == 1
    assert mock.method() == 2
    assert mock.method() == 3
    
    # Raise exception
    mock.fail.side_effect = ValueError("Error!")
    
    with pytest.raises(ValueError):
        mock.fail()

# =================== Async Mocking ===================

@pytest.mark.asyncio
async def test_async_mock(mocker):
    # Mock async function
    mock_fetch = mocker.patch("module.async_fetch")
    mock_fetch.return_value = {"data": "async result"}
    
    # Or use AsyncMock
    from unittest.mock import AsyncMock
    mock = AsyncMock(return_value={"data": "test"})
    
    result = await mock()
    assert result["data"] == "test"
'''
print(MOCK_CODE)

# =============================================================================
# 6. AI/ML SPECIFIC TESTING
# =============================================================================

print("\n" + "=" * 70)
print("6. AI/ML SPECIFIC TESTING")
print("=" * 70)

ML_TESTING = '''
import pytest
import numpy as np

# =================== Testing LLM Responses ===================

def test_llm_response_format(mocker):
    """Test that LLM response matches expected format."""
    
    mock_llm = mocker.Mock()
    mock_llm.generate.return_value = "The answer is 42."
    
    # Test
    response = mock_llm.generate("What is the meaning of life?")
    
    assert isinstance(response, str)
    assert len(response) > 0
    assert "42" in response

# =================== Testing Embeddings ===================

def test_embedding_dimensions(mocker):
    """Test embedding model output."""
    
    mock_embedder = mocker.Mock()
    mock_embedder.embed.return_value = np.random.randn(768)
    
    embedding = mock_embedder.embed("Hello world")
    
    assert embedding.shape == (768,)
    assert embedding.dtype == np.float64

def test_embedding_similarity():
    """Test semantic similarity."""
    
    def cosine_similarity(a, b):
        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
    
    # Similar embeddings should have high similarity
    similar_1 = np.array([1, 0, 0])
    similar_2 = np.array([0.9, 0.1, 0])
    
    sim = cosine_similarity(similar_1, similar_2)
    assert sim > 0.9

# =================== Testing RAG Pipeline ===================

class TestRAGPipeline:
    
    @pytest.fixture
    def mock_retriever(self, mocker):
        retriever = mocker.Mock()
        retriever.search.return_value = [
            {"content": "Document 1", "score": 0.9},
            {"content": "Document 2", "score": 0.8},
        ]
        return retriever
    
    @pytest.fixture
    def mock_llm(self, mocker):
        llm = mocker.Mock()
        llm.generate.return_value = "Based on the documents..."
        return llm
    
    def test_rag_retrieval(self, mock_retriever):
        """Test retrieval step."""
        results = mock_retriever.search("query")
        
        assert len(results) == 2
        assert results[0]["score"] > results[1]["score"]
    
    def test_rag_generation(self, mock_retriever, mock_llm):
        """Test full RAG pipeline."""
        # Retrieve
        docs = mock_retriever.search("query")
        context = "\\n".join([d["content"] for d in docs])
        
        # Generate
        response = mock_llm.generate(f"Context: {context}\\nQuery: test")
        
        assert "Based on" in response
        mock_llm.generate.assert_called_once()

# =================== Integration Testing with Real Models ===================

@pytest.mark.slow  # Mark as slow test
@pytest.mark.integration
def test_real_openai_call():
    """Integration test with real API (use sparingly)."""
    import os
    
    if not os.getenv("OPENAI_API_KEY"):
        pytest.skip("No API key available")
    
    from openai import OpenAI
    client = OpenAI()
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": "Say 'test'"}],
        max_tokens=10
    )
    
    assert "test" in response.choices[0].message.content.lower()
'''
print(ML_TESTING)

# =============================================================================
# 7. RUNNING TESTS
# =============================================================================

print("\n" + "=" * 70)
print("7. RUNNING TESTS")
print("=" * 70)

RUNNING = """
================================================================================
RUNNING TESTS
================================================================================

JUNIT (Maven):
```bash
mvn test                           # All tests
mvn test -Dtest=MyTest             # Specific test
mvn test -Dtest=MyTest#testMethod  # Specific method
```

PYTEST:
```bash
pytest                             # All tests
pytest test_file.py                # Specific file
pytest test_file.py::test_func     # Specific function
pytest test_file.py::TestClass     # Specific class
pytest -v                          # Verbose
pytest -x                          # Stop on first failure
pytest --pdb                       # Debug on failure
pytest -k "pattern"                # Filter by name pattern
pytest -m slow                     # Run tests marked as slow
pytest --cov=myapp                 # With coverage
pytest -n 4                        # Parallel (pytest-xdist)
```

COMMON PYTEST PLUGINS:
- pytest-cov: Coverage reporting
- pytest-mock: Easier mocking
- pytest-asyncio: Async test support
- pytest-xdist: Parallel execution
- pytest-timeout: Timeout support

CONFIGURATION (pytest.ini or pyproject.toml):
```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_functions = test_*
markers =
    slow: marks tests as slow
    integration: marks integration tests
```
"""
print(RUNNING)

# =============================================================================
# 8. QUICK REFERENCE
# =============================================================================

print("\n" + "=" * 70)
print("8. QUICK REFERENCE")
print("=" * 70)

QUICK_REF = """
================================================================================
JUNIT TO PYTEST QUICK REFERENCE
================================================================================

┌──────────────────────────┬──────────────────────────────────────────┐
│ JUnit                    │ Pytest                                   │
├──────────────────────────┼──────────────────────────────────────────┤
│ @Test                    │ def test_*():                            │
│ @BeforeEach              │ @pytest.fixture                          │
│ @AfterEach               │ @pytest.fixture with yield               │
│ @BeforeAll               │ @pytest.fixture(scope="session")         │
│ @Disabled                │ @pytest.mark.skip                        │
│ @ParameterizedTest       │ @pytest.mark.parametrize                 │
│ assertEquals(a, b)       │ assert a == b                            │
│ assertThrows             │ with pytest.raises(Exception)            │
│ @Mock (Mockito)          │ mocker.Mock() or @patch                  │
│ verify()                 │ mock.assert_called_*()                   │
│ when().thenReturn()      │ mock.return_value = ...                  │
│ mvn test                 │ pytest                                   │
└──────────────────────────┴──────────────────────────────────────────┘

KEY DIFFERENCES:
1. No annotations needed - just name functions test_*
2. assert keyword instead of assertion methods
3. Fixtures are more flexible than @Before
4. Built-in parametrization
5. Better error messages out of the box
"""
print(QUICK_REF)

print("\n" + "=" * 70)
print("✅ Testing Comparison Complete!")
print("=" * 70)
