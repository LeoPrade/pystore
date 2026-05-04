import time, json
from pystore.linked_list import LinkedList

class HashMap:
    def __init__(self, size=10):
        self.size = size
        self.buckets = [LinkedList() for _ in range(size)]
    
    def _hash(self, string_key):
        count = 0
        for char in string_key:
            count += ord(char)
        hash_wert = count % len(self.buckets)
        return hash_wert
    
    def set(self, key, value, ttl=None):
        if ttl is not None:
            ttl = time.time() + ttl
        linked_list = self.buckets[self._hash(key)]
        for (k, v, t) in linked_list: 
            if k == key:
                linked_list.delete((k, v, t))
        linked_list.append((key, value, ttl))
        load_factor = len(self) / len(self.buckets)
        if load_factor > 0.75: 
            self._resize()

    def get(self, key):
        linked_list = self.buckets[self._hash(key)]
        for (k, v, t) in linked_list:
            if k == key:
                return v
        return None

    def delete(self, key):
        linked_list = self.buckets[self._hash(key)]
        for (k, v, t) in linked_list: 
            if k == key:
                linked_list.delete((k, v, t))
                return True
        else:
            return False
    
    def __len__(self):
        count = 0
        for list in self.buckets:
            current = list.head
            while current is not None:
                count += 1
                current = current.next
        return count
    
    def __contains__(self, key):
        if self.get(key) is None:
            return False
        else:
            return True
    
    def __iter__(self):
        for k, v in self.items():
            yield (k, v)
    
    def keys(self):
        key_list = []
        for list in self.buckets:
            for k, v, t in list:
                key_list.append(k)
        return key_list
    
    def values(self):
        value_list = []
        for list in self.buckets:
            for k, v, t in list:
                value_list.append(v)
        return value_list
    
    def items(self):
        key_value_list = []
        for list in self.buckets:
            for k, v, t in list:
                key_value_list.append((k, v))
        return key_value_list

    def _resize(self):
        key_value_pairs = self.items()
        self.buckets = [LinkedList() for _ in range(len(self.buckets)*2)]  
        for k, v in key_value_pairs:
            self.set(k, v)
        return self.buckets
    
    def expired_keys(self, ):
        for list in self.buckets: 
            for k, v, t in list:
                if t is not None and t < time.time():
                    yield k

class PersistentStore:
    def __init__(self, filename):
        self.filename = filename
        self.store = HashMap()
    
    def __enter__(self):
        try: 
            with open(self.filename) as f:
                data = json.load(f)
                for k, v in data.items():
                    self.store.set(k, v)
        except FileNotFoundError:
            pass
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        with open(self.filename, "w") as f: 
            items = dict(self.store.items())
            json.dump(items, f)
        return self