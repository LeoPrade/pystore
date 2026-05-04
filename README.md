# PyStore

A lightweight in-memory key-value store built from scratch in pure Python — no external dependencies, no frameworks. Built as a learning project covering core computer science fundamentals.

---

## Features

- **HashMap** — custom hash map with chaining, dynamic resizing, and TTL support
- **LinkedList** — singly linked list with Stack and Queue implementations
- **BST** — binary search tree with recursive insert, search, delete, and traversals
- **Decorators** — `@timer` decorator for measuring function execution time
- **Generators** — lazy `expired_keys()` generator for TTL-based cache invalidation
- **Context Manager** — `PersistentStore` for automatic JSON serialization/deserialization
- **Full test coverage** with pytest

---

## Installation

**Requirements:**
- Python 3.10+
- pytest

```bash
git clone https://github.com/LeoPrade/pystore.git
cd pystore
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## Usage

### HashMap

```python
from pystore import HashMap

store = HashMap()
store.set("name", "Leo")
store.get("name")        # "Leo"
store.delete("name")
"name" in store          # False

# TTL — key expires after 10 seconds
store.set("session", "abc123", ttl=10)

# Iterate over expired keys
for key in store.expired_keys():
    store.delete(key)
```

### PersistentStore (Context Manager)

```python
from pystore import PersistentStore

# Data is loaded on enter, saved on exit
with PersistentStore("data.json") as store:
    store.store.set("name", "Leo")
# data.json is written automatically
```

### LinkedList, Stack, Queue

```python
from pystore import LinkedList
from pystore.linked_list import Stack, Queue

ll = LinkedList()
ll.append(1)
ll.prepend(0)
ll.delete(1)
ll.reverse()

stack = Stack()
stack.push(1)
stack.pop()   # 1

queue = Queue()
queue.enqueue(1)
queue.dequeue()  # 1
```

### BST

```python
from pystore import BST

bst = BST()
bst.insert(5)
bst.insert(3)
bst.insert(7)

bst.search(3)    # True
bst.inorder()    # [3, 5, 7] — always sorted
bst.min()        # 3
bst.max()        # 7
bst.height()     # 2
bst.delete(3)
```

### @timer Decorator

```python
from pystore.decorator import timer

@timer
def slow_function(n):
    return sum(range(n))

slow_function(1000000)  # prints execution time
```

---

## Project Structure

```
pystore/
├── pystore/
│   ├── __init__.py
│   ├── hashmap.py       # HashMap, PersistentStore
│   ├── linked_list.py   # LinkedList, Stack, Queue
│   ├── BST.py           # Binary Search Tree
│   └── decorator.py     # @timer decorator
├── tests/
│   ├── test_hashmap.py
│   ├── test_linked_list.py
│   ├── test_BST.py
│   └── test_timer_dec.py
├── COMPLEXITY.md        # Big-O analysis: HashMap vs. BST
├── requirements.txt
└── README.md
```

---

## Running Tests

```bash
pytest
```

---

## Complexity

See [COMPLEXITY.md](COMPLEXITY.md) for a full Big-O analysis comparing HashMap and BST.

| Operation | HashMap (avg) | BST (avg) |
|-----------|---------------|-----------|
| Lookup | O(1) | O(log n) |
| Insert | O(1) amortized | O(log n) |
| Delete | O(1) | O(log n) |
| Sorted output | ❌ | ✅ O(n) |
| Min/Max | O(n) | O(log n) |