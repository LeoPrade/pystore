from pystore.decorator import timer, say_hello

def test_timer():
    @timer
    def add(a, b):
        return a + b
    
    result = add(2, 3)
    assert result == 5