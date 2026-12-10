class Node:
    def __init__(self, key=-1, val=-1, f=1):
        self.key = key
        self.val = val
        self.f = f
        self.next = self.prev = None

class LRU_DLL:
    def __init__(self):
        self.left = self.right = Node()
        self.left.next, self.right.prev = self.right, self.left
        self.size = 0

    def insert(self, node):
        prev, next = self.right.prev, self.right
        prev.next = next.prev = node
        node.prev, node.next = prev, next
        self.size += 1

    def remove(self, node):
        prev, next = node.prev, node.next
        prev.next, next.prev = next, prev
        self.size -= 1

    def pop_LRU(self):
        if self.size == 0:
            return None
        
        lru = self.left.next
        self.remove(lru)
        return lru

class LFUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.freq = defaultdict(LRU_DLL)
        self.cap = capacity
        self.size = 0
        self.minF = 0                       

    def increment_freq(self, node):
        self.freq[node.f].remove(node)
        if node.f == self.minF and self.freq[node.f].size == 0:
            del self.freq[node.f]
            self.minF += 1
        
        node.f += 1
        self.freq[node.f].insert(node)

    def get(self, key: int) -> int:
        if key in self.cache:
            self.increment_freq(self.cache[key])
            return self.cache[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if self.cap == 0:
            return None

        if self.size == self.cap:           # if max capacity
            lfu_dll = self.freq[self.minF]  # find LFU key
            lru_node = lfu_dll.pop_LRU()    # remove LRU node

            if lru_node is not None:        # remove from cache
                del self.cache[lru_node.key]
                self.size -= 1
            
            if lfu_dll.size == 0:           # remove from freq
                del self.freq[self.minF]
        
        if key in self.cache:
            self.cache[key].val = value
            self.increment_freq(self.cache[key])
        else:
            node = Node(key, value)
            self.cache[key] = node
            self.freq[1].insert(node)
            self.size += 1
            self.minF = 1

# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)