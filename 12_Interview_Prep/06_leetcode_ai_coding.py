"""
================================================================================
LEETCODE + AI CODING CHALLENGES FOR FAANG
================================================================================

Essential coding problems for GenAI/ML engineering roles.
Covers: Data structures, algorithms, ML-specific, and system coding.
"""

print("=" * 70)
print("LEETCODE + AI CODING CHALLENGES")
print("=" * 70)

from typing import List, Dict, Optional, Tuple, Any
from collections import defaultdict, deque, Counter
from dataclasses import dataclass
import heapq
import math


# =============================================================================
# SECTION 1: ESSENTIAL DATA STRUCTURES
# =============================================================================

print("\n" + "=" * 50)
print("SECTION 1: ESSENTIAL DATA STRUCTURES")
print("=" * 50)


# -----------------------------------------------------------------------------
# LRU Cache (FAANG Favorite - Used in Embedding Cache)
# -----------------------------------------------------------------------------

class LRUCache:
    """
    LeetCode 146: LRU Cache
    Used in: Embedding cache, response cache
    Time: O(1) for get/put
    """
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache: Dict[int, int] = {}
        self.order: List[int] = []  # Simple list-based (use OrderedDict in production)
    
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        # Move to end (most recently used)
        self.order.remove(key)
        self.order.append(key)
        return self.cache[key]
    
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.order.remove(key)
        elif len(self.cache) >= self.capacity:
            # Remove least recently used
            lru_key = self.order.pop(0)
            del self.cache[lru_key]
        
        self.cache[key] = value
        self.order.append(key)


# Test LRU Cache
cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
print(f"LRU Cache: get(1) = {cache.get(1)}")  # 1
cache.put(3, 3)  # Evicts key 2
print(f"LRU Cache: get(2) = {cache.get(2)}")  # -1


# -----------------------------------------------------------------------------
# Trie (Prefix Tree - Used in Autocomplete)
# -----------------------------------------------------------------------------

class TrieNode:
    def __init__(self):
        self.children: Dict[str, 'TrieNode'] = {}
        self.is_end: bool = False
        self.count: int = 0  # For ranking


class Trie:
    """
    LeetCode 208: Implement Trie
    Used in: Search autocomplete, token lookup
    """
    
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        node.count += 1
    
    def search(self, word: str) -> bool:
        node = self._traverse(word)
        return node is not None and node.is_end
    
    def starts_with(self, prefix: str) -> bool:
        return self._traverse(prefix) is not None
    
    def _traverse(self, s: str) -> Optional[TrieNode]:
        node = self.root
        for char in s:
            if char not in node.children:
                return None
            node = node.children[char]
        return node
    
    def autocomplete(self, prefix: str, limit: int = 5) -> List[str]:
        """Get top suggestions for prefix."""
        node = self._traverse(prefix)
        if not node:
            return []
        
        results = []
        self._dfs(node, prefix, results)
        return sorted(results, key=lambda x: -x[1])[:limit]
    
    def _dfs(self, node: TrieNode, path: str, results: List):
        if node.is_end:
            results.append((path, node.count))
        for char, child in node.children.items():
            self._dfs(child, path + char, results)


# Test Trie
trie = Trie()
for word in ["apple", "app", "application", "apply", "banana"]:
    trie.insert(word)
print(f"Trie: search('app') = {trie.search('app')}")
print(f"Trie: autocomplete('app') = {[w for w, _ in trie.autocomplete('app')]}")


# -----------------------------------------------------------------------------
# Min Heap / Priority Queue (Used in Top-K, Ranking)
# -----------------------------------------------------------------------------

class TopKFinder:
    """
    LeetCode 215: Kth Largest Element
    Used in: Top-K retrieval, ranking
    """
    
    def __init__(self, k: int):
        self.k = k
        self.heap: List[float] = []  # Min heap of size k
    
    def add(self, val: float) -> Optional[float]:
        """Add value, return kth largest."""
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        elif val > self.heap[0]:
            heapq.heapreplace(self.heap, val)
        
        return self.heap[0] if len(self.heap) == self.k else None
    
    def get_top_k(self) -> List[float]:
        """Get top k in descending order."""
        return sorted(self.heap, reverse=True)


# Test Top-K
finder = TopKFinder(3)
scores = [0.5, 0.8, 0.3, 0.9, 0.7, 0.95]
for s in scores:
    finder.add(s)
print(f"Top-K: top 3 = {finder.get_top_k()}")


# =============================================================================
# SECTION 2: GRAPH ALGORITHMS (Agent Workflows)
# =============================================================================

print("\n" + "=" * 50)
print("SECTION 2: GRAPH ALGORITHMS")
print("=" * 50)


# -----------------------------------------------------------------------------
# Topological Sort (DAG Execution Order)
# -----------------------------------------------------------------------------

def topological_sort(graph: Dict[str, List[str]]) -> List[str]:
    """
    LeetCode 207/210: Course Schedule
    Used in: Workflow execution order, dependency resolution
    """
    in_degree = defaultdict(int)
    for node in graph:
        for neighbor in graph[node]:
            in_degree[neighbor] += 1
    
    # Start with nodes having no dependencies
    queue = deque([n for n in graph if in_degree[n] == 0])
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph.get(node, []):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    if len(result) != len(graph):
        return []  # Cycle detected
    return result


# Test topological sort
workflow = {
    "load_data": ["chunk"],
    "chunk": ["embed"],
    "embed": ["store"],
    "store": []
}
print(f"Topological Sort: {topological_sort(workflow)}")


# -----------------------------------------------------------------------------
# BFS/DFS - State Machine Traversal
# -----------------------------------------------------------------------------

def find_all_paths(graph: Dict[str, List[str]], start: str, end: str) -> List[List[str]]:
    """
    Find all paths in a state machine (agent workflow).
    """
    paths = []
    
    def dfs(node: str, path: List[str]):
        if node == end:
            paths.append(path[:])
            return
        
        for neighbor in graph.get(node, []):
            if neighbor not in path:  # Avoid cycles
                path.append(neighbor)
                dfs(neighbor, path)
                path.pop()
    
    dfs(start, [start])
    return paths


# Test path finding
agent_graph = {
    "start": ["research", "write"],
    "research": ["analyze", "write"],
    "analyze": ["write"],
    "write": ["review"],
    "review": ["end"],
    "end": []
}
paths = find_all_paths(agent_graph, "start", "end")
print(f"Agent Paths: {len(paths)} paths found")


# =============================================================================
# SECTION 3: STRING/TEXT PROCESSING
# =============================================================================

print("\n" + "=" * 50)
print("SECTION 3: STRING/TEXT PROCESSING")
print("=" * 50)


# -----------------------------------------------------------------------------
# Sliding Window - Chunk Text
# -----------------------------------------------------------------------------

def chunk_text_with_overlap(text: str, chunk_size: int, overlap: int) -> List[str]:
    """
    Chunk text with sliding window overlap.
    Used in: RAG text chunking
    """
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    
    return chunks


text = "This is a sample text for demonstrating text chunking with overlap."
chunks = chunk_text_with_overlap(text, 20, 5)
print(f"Chunking: {len(chunks)} chunks")
for i, c in enumerate(chunks[:3]):
    print(f"  Chunk {i}: '{c}'")


# -----------------------------------------------------------------------------
# String Matching - Fuzzy Search
# -----------------------------------------------------------------------------

def levenshtein_distance(s1: str, s2: str) -> int:
    """
    Edit distance between two strings.
    Used in: Fuzzy matching, spell correction
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(
                    dp[i-1][j],    # Delete
                    dp[i][j-1],    # Insert
                    dp[i-1][j-1]   # Replace
                )
    
    return dp[m][n]


print(f"Edit Distance: 'kitten' → 'sitting' = {levenshtein_distance('kitten', 'sitting')}")


# =============================================================================
# SECTION 4: ML-SPECIFIC ALGORITHMS
# =============================================================================

print("\n" + "=" * 50)
print("SECTION 4: ML-SPECIFIC ALGORITHMS")
print("=" * 50)


# -----------------------------------------------------------------------------
# Cosine Similarity (Vector Search)
# -----------------------------------------------------------------------------

def cosine_similarity(a: List[float], b: List[float]) -> float:
    """
    Cosine similarity between two vectors.
    Used in: Semantic search, embedding comparison
    """
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))
    
    if norm_a == 0 or norm_b == 0:
        return 0.0
    
    return dot / (norm_a * norm_b)


v1 = [1.0, 2.0, 3.0]
v2 = [1.0, 2.0, 3.5]
v3 = [-1.0, -2.0, -3.0]
print(f"Cosine Similarity: v1·v2 = {cosine_similarity(v1, v2):.3f}")
print(f"Cosine Similarity: v1·v3 = {cosine_similarity(v1, v3):.3f}")


# -----------------------------------------------------------------------------
# Softmax (Attention Scores)
# -----------------------------------------------------------------------------

def softmax(scores: List[float], temperature: float = 1.0) -> List[float]:
    """
    Softmax with temperature.
    Used in: Attention mechanism, sampling
    """
    scaled = [s / temperature for s in scores]
    max_score = max(scaled)
    exp_scores = [math.exp(s - max_score) for s in scaled]
    total = sum(exp_scores)
    return [e / total for e in exp_scores]


scores = [2.0, 1.0, 0.5]
print(f"Softmax (temp=1): {[f'{p:.3f}' for p in softmax(scores, 1.0)]}")
print(f"Softmax (temp=0.5): {[f'{p:.3f}' for p in softmax(scores, 0.5)]}")


# -----------------------------------------------------------------------------
# K-Nearest Neighbors (Simple Retrieval)
# -----------------------------------------------------------------------------

def knn_search(query: List[float], vectors: List[List[float]], k: int) -> List[Tuple[int, float]]:
    """
    K-nearest neighbors search.
    Used in: Vector retrieval (brute force baseline)
    """
    similarities = []
    for i, vec in enumerate(vectors):
        sim = cosine_similarity(query, vec)
        similarities.append((i, sim))
    
    # Sort by similarity descending
    similarities.sort(key=lambda x: -x[1])
    return similarities[:k]


vectors = [
    [1.0, 0.0, 0.0],
    [0.9, 0.1, 0.0],
    [0.0, 1.0, 0.0],
    [0.0, 0.0, 1.0]
]
query = [0.95, 0.05, 0.0]
results = knn_search(query, vectors, k=2)
print(f"KNN Search: top 2 = {results}")


# -----------------------------------------------------------------------------
# Batch Processing with Sliding Window
# -----------------------------------------------------------------------------

def process_in_batches(items: List[Any], batch_size: int):
    """
    Generator for batch processing.
    Used in: Embedding generation, API calls
    """
    for i in range(0, len(items), batch_size):
        yield items[i:i + batch_size]


items = list(range(10))
batches = list(process_in_batches(items, 3))
print(f"Batching: {batches}")


# =============================================================================
# SECTION 5: CONCURRENCY PATTERNS
# =============================================================================

print("\n" + "=" * 50)
print("SECTION 5: CONCURRENCY PATTERNS")
print("=" * 50)


# -----------------------------------------------------------------------------
# Rate Limiter (Token Bucket)
# -----------------------------------------------------------------------------

import time

class TokenBucketRateLimiter:
    """
    Token bucket rate limiter.
    Used in: API rate limiting
    """
    
    def __init__(self, tokens_per_second: float, max_tokens: int):
        self.tokens_per_second = tokens_per_second
        self.max_tokens = max_tokens
        self.tokens = max_tokens
        self.last_refill = time.time()
    
    def _refill(self):
        now = time.time()
        elapsed = now - self.last_refill
        new_tokens = elapsed * self.tokens_per_second
        self.tokens = min(self.max_tokens, self.tokens + new_tokens)
        self.last_refill = now
    
    def try_acquire(self, tokens: int = 1) -> bool:
        self._refill()
        if self.tokens >= tokens:
            self.tokens -= tokens
            return True
        return False


limiter = TokenBucketRateLimiter(tokens_per_second=2, max_tokens=5)
results = [limiter.try_acquire() for _ in range(7)]
print(f"Rate Limiter: {results}")  # First 5 True, then False


# -----------------------------------------------------------------------------
# Semaphore Pattern (Concurrency Limit)
# -----------------------------------------------------------------------------

class SimpleSemaphore:
    """
    Simple semaphore for limiting concurrent operations.
    Used in: Parallel API calls, resource pooling
    """
    
    def __init__(self, max_concurrent: int):
        self.max_concurrent = max_concurrent
        self.current = 0
    
    def acquire(self) -> bool:
        if self.current < self.max_concurrent:
            self.current += 1
            return True
        return False
    
    def release(self):
        if self.current > 0:
            self.current -= 1


sem = SimpleSemaphore(3)
acquired = [sem.acquire() for _ in range(5)]
print(f"Semaphore: {acquired}")  # [True, True, True, False, False]


# =============================================================================
# SECTION 6: COMMON INTERVIEW PROBLEMS
# =============================================================================

print("\n" + "=" * 50)
print("SECTION 6: COMMON INTERVIEW PROBLEMS")
print("=" * 50)


# -----------------------------------------------------------------------------
# Two Sum (Classic)
# -----------------------------------------------------------------------------

def two_sum(nums: List[int], target: int) -> List[int]:
    """LeetCode 1: Two Sum - O(n) with hash map."""
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []


print(f"Two Sum: {two_sum([2, 7, 11, 15], 9)}")


# -----------------------------------------------------------------------------
# Merge Intervals (Used in Time-based Aggregation)
# -----------------------------------------------------------------------------

def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    """LeetCode 56: Merge Intervals."""
    if not intervals:
        return []
    
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    
    return merged


print(f"Merge Intervals: {merge_intervals([[1,3],[2,6],[8,10],[15,18]])}")


# -----------------------------------------------------------------------------
# Valid Parentheses (Used in JSON Parsing)
# -----------------------------------------------------------------------------

def valid_parentheses(s: str) -> bool:
    """LeetCode 20: Valid Parentheses."""
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:
            if not stack or stack.pop() != mapping[char]:
                return False
        else:
            stack.append(char)
    
    return len(stack) == 0


print(f"Valid Parentheses: '()[]{{}}' = {valid_parentheses('()[]{}')}")
print(f"Valid Parentheses: '([)]' = {valid_parentheses('([)]')}")


# =============================================================================
# SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("✅ LEETCODE + AI CODING CHALLENGES COMPLETE!")
print("=" * 70)
print("""
COVERED:
━━━━━━━━
Data Structures:
  ✓ LRU Cache (embedding cache)
  ✓ Trie (autocomplete)
  ✓ Priority Queue / Top-K
  
Graphs:
  ✓ Topological Sort (workflow ordering)
  ✓ BFS/DFS (state machine traversal)
  
Strings:
  ✓ Sliding Window (text chunking)
  ✓ Edit Distance (fuzzy matching)
  
ML-Specific:
  ✓ Cosine Similarity
  ✓ Softmax
  ✓ KNN Search
  ✓ Batch Processing
  
Concurrency:
  ✓ Rate Limiter (token bucket)
  ✓ Semaphore
  
Classic LeetCode:
  ✓ Two Sum
  ✓ Merge Intervals
  ✓ Valid Parentheses
""")
