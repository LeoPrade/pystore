from pystore.linked_list import Node, LinkedList, Stack, Queue
import time, json

def test_append_empty():
    linked_list = LinkedList()
    linked_list.append(1)
    assert linked_list.head.value == 1

def test_append_not_empty():
    linked_list = LinkedList()
    linked_list.append(1)
    linked_list.append(2)
    assert linked_list.head.next.value == 2

def test_prepend_empty():
    linked_list = LinkedList()
    linked_list.prepend(1)
    assert linked_list.head.value == 1

def test_prepend_not_empty():
    linked_list = LinkedList()
    linked_list.prepend(1)
    linked_list.prepend(2)
    assert linked_list.head.value == 2

def test_search_value_found():
    linked_list = LinkedList()
    linked_list.append(1)
    linked_list.append(2)
    assert linked_list.search(2) == True

def test_search_value_not_found():
    linked_list = LinkedList()
    linked_list.append(1)
    linked_list.append(3)
    assert linked_list.search(2) == False

def test_search_head_value_():
    linked_list = LinkedList()
    linked_list.append(1)
    linked_list.append(3)
    assert linked_list.search(1) == True

def test_delete_empty():
    linked_list = LinkedList()
    assert linked_list.delete(1) == False

def test_delete_first():
    linked_list = LinkedList()
    linked_list.append(1)
    linked_list.delete(1)
    assert linked_list.search(1) == False

def test_delete_middle():
    linked_list = LinkedList()
    linked_list.append(1)
    linked_list.append(2)
    linked_list.append(3)
    linked_list.delete(2)
    assert linked_list.search(2) == False
    assert linked_list.search(1) == True
    assert linked_list.search(3) == True

def test_delete_last():
    linked_list = LinkedList()
    linked_list.append(1)
    linked_list.append(2)
    linked_list.append(3)
    linked_list.delete(3)
    assert linked_list.search(3) == False
    assert linked_list.search(1) == True
    assert linked_list.search(2) == True

def test_len_empty():
    linked_list = LinkedList()
    assert len(linked_list) == 0

def test_len_non_empty():
    linked_list = LinkedList()
    linked_list.append(1)
    linked_list.append(2)
    linked_list.append(3)
    assert len(linked_list) == 3

def test_iter_empty():
    linked_list = LinkedList()
    result = []
    for value in linked_list:
        result.append(value)
    assert result == []

def test_iter_non_empty():
    linked_list = LinkedList()
    linked_list.append(1)
    linked_list.append(2)
    linked_list.append(3)
    result = []
    for value in linked_list:
        result.append(value)
    assert result == [1, 2, 3]

def test_reverse():
    linked_list = LinkedList()
    linked_list.append(1)
    linked_list.append(2)
    linked_list.append(3)
    linked_list.reverse()
    result = []
    for value in linked_list:
        result.append(value)
    assert result == [3, 2, 1]

def test_reverse_empty():
    linked_list = LinkedList()
    linked_list.reverse()
    assert linked_list.head is None

def test_reverse_one():
    linked_list = LinkedList()
    linked_list.append(1)
    linked_list.reverse()
    result = []
    for value in linked_list:
        result.append(value)
    assert result == [1]

def test_stack_push():
    stack = Stack()
    stack.push(1)
    assert stack.data.head.value == 1

def test_stack_pop_empty():
    stack = Stack()
    result = stack.pop()
    assert result is False

def test_stack_pop_non_empty():
    stack = Stack()
    stack.push(1)
    result = stack.pop()
    assert result == 1

def test_queue_enqueue():
    queue = Queue()
    queue.enqueue(1)
    assert queue.data.head.value == 1

def test_queue_dequeue_empty():
    queue = Queue()
    result = queue.dequeue()
    assert result is False

def test_queue_dequeue_non_empty():
    queue = Queue()
    queue.enqueue(1)
    result = queue.dequeue()
    assert result == 1
    
