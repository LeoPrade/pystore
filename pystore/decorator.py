import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        starttime = time.time()
        result = func(*args, **kwargs)
        endtime = time.time()
        print(endtime - starttime)
        return result
    return wrapper

@timer
def say_hello():
    return "hello"

if __name__ == '__decorator__':
    say_hello()