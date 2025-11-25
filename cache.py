from collections import OrderedDict

class LRU:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        
        # Mark as recently used
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        # If key exists, move to end (most recent)
        if key in self.cache:
            self.cache.move_to_end(key)
        
        self.cache[key] = value

        # If over capacity → remove least recently used (first key)
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)   # LRU removed
            
cache = LRU(2)
cache.put(1,"A")
cache.put(2,"B")
print(cache.get(1))
print(cache.cache)
print(cache.get(2))
print(cache.cache)

cache.put(3,"C")
print(cache.cache)
print(cache.get(1))
