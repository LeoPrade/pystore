from pystore.BST import Node, BST
def test_BST_insert():
    bst = BST()
    bst.insert(5)
    bst.insert(3)
    bst.insert(7)
    assert bst.root.value == 5
    assert bst.root.left.value == 3
    assert bst.root.right.value == 7

def test_BST_search():
    bst = BST()
    bst.insert(5)
    bst.insert(3)
    bst.insert(7)
    assert bst.search(7)
    assert bst.search(3)
    assert bst.search(5)

def test_BST_search_empty():
    bst = BST()
    assert bst.search(7) == False

def test_BST_search_wrong():
    bst = BST()
    bst.insert(5)
    bst.insert(3)
    bst.insert(7)
    assert bst.search(8) == False

def test_BST_delete_root():
    bst = BST()
    bst.insert(5)
    bst.insert(3)
    bst.insert(7)
    bst.delete(5)
    assert bst.search(5) == False

def test_BST_delete_one_child():
    bst = BST()
    bst.insert(5)
    bst.insert(3)
    bst.insert(7)
    bst.delete(3)
    assert bst.search(3) == False

def test_BST_delete_two_child():
    bst = BST()
    bst.insert(5)
    bst.insert(3)
    bst.insert(7)
    bst.insert(4)
    bst.insert(6)
    bst.insert(1)
    bst.delete(3)
    assert bst.search(3) == False

def test_BST_delete_empty():
    bst = BST()
    assert bst.search(8) == False

def test_BST_inorder():
    bst = BST()
    bst.insert(5)
    bst.insert(3)
    bst.insert(7)
    bst.insert(4)
    bst.insert(6)
    bst.insert(1)
    assert bst.inorder() == [1, 3, 4, 5, 6, 7]

def test_BST_preorder():
    bst = BST()
    bst.insert(5)
    bst.insert(3)
    bst.insert(7)
    bst.insert(4)
    bst.insert(6)
    bst.insert(1)
    assert bst.preorder() == [5, 3, 1, 4, 7, 6]

def test_BST_postorder():
    bst = BST()
    bst.insert(5)
    bst.insert(3)
    bst.insert(7)
    bst.insert(4)
    bst.insert(6)
    bst.insert(1)
    assert bst.postorder() == [1, 4, 3, 6, 7, 5]

def test_BST_inorder_empty():
    bst = BST()
    assert bst.inorder() == False

def test_BST_preorder_empty():
    bst = BST()
    assert bst.preorder() == False

def test_BST_postorde_empty():
    bst = BST()
    assert bst.postorder() == False

def test_BST_min():
    bst = BST()
    bst.insert(5)
    bst.insert(3)
    bst.insert(7)
    bst.insert(4)
    bst.insert(6)
    bst.insert(1)
    assert bst.min() == 1

def test_BST_max():
    bst = BST()
    bst.insert(5)
    bst.insert(3)
    bst.insert(7)
    bst.insert(4)
    bst.insert(6)
    bst.insert(1)
    assert bst.max() == 7

def test_BST_height():
    bst = BST()
    bst.insert(5)
    bst.insert(3)
    bst.insert(7)
    bst.insert(4)
    bst.insert(6)
    bst.insert(1)
    assert bst.height() == 3

def test_BST_min_empty():
    bst = BST()
    assert bst.min() == False

def test_BST_max_empty():
    bst = BST()
    assert bst.max() == False

def test_BST_height_empty():
    bst = BST()
    assert bst.height() == False

def test_degeneration():
    bst = BST()
    bst.insert(1)
    bst.insert(2)
    bst.insert(3)
    bst.insert(4)
    bst.insert(5)
    bst.insert(6)
    assert bst.height() == 6