class Node:
    def __init__(self, value, right=None, left=None):
        self.value = value
        self.right = right
        self.left = left

class BST:
    def __init__(self, root=None):
        self.root = root
    
    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert(self.root, value)


    def _insert(self, node, value):
        if node.value > value and node.left is None:
            node.left = Node(value)
        elif node.value < value and node.right is None:
            node.right = Node(value)
        else:
            if node.value > value:
                self._insert(node.left, value)
            else:
                self._insert(node.right, value)

    def search(self, value):
        if self.root is None:
            return False
        else: 
            return self._search(self.root, value)
    
    def _search(self, node, value):
        if node is None:
            return False
        elif node.value == value:
            return True
        else:
            if node.value > value:
                return self._search(node.left, value)
            else:
                return self._search(node.right, value)
    
    def delete(self, value):
        if self.root is None:
            return False
        self.root = self._delete(self.root, value)

    def _delete(self, node, value):
        if node is None:
            return None
        if value < node.value:
            node.left = self._delete(node.left, value)
        elif value > node.value:
            node.right = self._delete(node.right, value)
        else:
            # Fall 1: keine Kinder
            if node.left is None and node.right is None:
                return None
            # Fall 2: ein Kind
            elif node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            # Fall 3: zwei Kinder — In-Order Successor
            else:
                successor = node.right
                while successor.left is not None:
                    successor = successor.left
                node.value = successor.value
                node.right = self._delete(node.right, successor.value)
        return node

    def inorder(self):
        result = []
        if self.root is None:
            return False
        self._inorder(self.root, result)
        return result
    
    def _inorder(self, node, result):
        if node is None:
            return
        self._inorder(node.left, result)
        result.append(node.value)
        self._inorder(node.right, result)
    
    def preorder(self):
        result = []
        if self.root is None:
            return False
        self._preorder(self.root, result)
        return result
    
    def _preorder(self, node, result):
        if node is None:
            return
        result.append(node.value)
        self._preorder(node.left, result)
        self._preorder(node.right, result)
    
    def postorder(self):
        result = []
        if self.root is None:
            return False
        self._postorder(self.root, result)
        return result
    
    def _postorder(self, node, result):
        if node is None:
            return
        self._postorder(node.left, result)
        self._postorder(node.right, result)
        result.append(node.value)
    
    def min(self):
        if self.root is None:
            return False
        else:
            current = self.root
            while current.left is not None:
                current = current.left
        return current.value

    def max(self):
        if self.root is None:
            return False
        else:
            current = self.root
            while current.right is not None:
                current = current.right
        return current.value
    
    def height(self):
        if self.root is None:
            return False
        else:
            return self._height(self.root)
    
    def _height(self, node):
        if node is None:
            return 0
        else:
            return max(self._height(node.left), self._height(node.right)) + 1