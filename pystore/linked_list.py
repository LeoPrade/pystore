class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

class LinkedList: 
    def __init__(self, head=None):
        self.head = head
    
    def append(self, value):
        if self.head == None:
            self.head = Node(value)
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = Node(value)
    
    def prepend(self, value):
        if self.head == None:
            self.head = Node(value)
        else:
            current_head = self.head
            self.head = Node(value)
            self.head.next = current_head
    
    def search(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def delete(self, value):
        if self.head is None:
            return False
        elif self.head.value == value:
            self.head = self.head.next
        else: 
            current = self.head
            while current.value != value:
                if current.next is None:
                    return False
                prev = current
                current = current.next
            prev.next = current.next
    
    def __len__(self):
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count
    
    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.value
            current = current.next
    
    def reverse(self):
        current = self.head
        prev = None
        while current is not None:
            next = current.next
            current.next = prev
            prev = current
            current = next
        self.head = prev

class Stack:
    def __init__(self):
        self.data = LinkedList()

    def push(self, value):
        self.data.prepend(value)

    def pop(self):
        if self.data.head is None:
            return False
        value = self.data.head.value
        self.data.delete(self.data.head.value)
        return value

class Queue:
    def __init__(self):
        self.data = LinkedList()
        
    def enqueue(self, value):
        self.data.append(value)
    
    def dequeue(self):
        if self.data.head is None:
            return False
        value = self.data.head.value
        self.data.delete(self.data.head.value)
        return value