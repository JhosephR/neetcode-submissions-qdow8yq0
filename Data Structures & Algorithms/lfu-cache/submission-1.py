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
        self.size = 0                           # tracks DLLs size

    def insert(self, node):
        prev, next = self.right.prev, self.right
        prev.next = next.prev = node
        node.prev, node.next = prev, next
        self.size += 1

    def remove(self, node):
        prev, next = node.prev, node.next
        prev.next, next.prev = next, prev
        self.size -= 1

    def pop_LRU(self):                           # custom LRU pop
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
        self.lfu = 0                               # tracks min frequency                       

    def increment_freq(self, node):
        self.freq[node.f].remove(node)
        if node.f == self.lfu and self.freq[node.f].size == 0:
            self.lfu += 1                          # No need to delete DLL
                                                   # They act like reusable empty buckets
        node.f += 1
        self.freq[node.f].insert(node)

    def get(self, key: int) -> int:
        if key in self.cache:
            self.increment_freq(self.cache[key])
            return self.cache[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if self.cap <= 0:
            return None

        if key in self.cache:
            self.cache[key].val = value
            self.increment_freq(self.cache[key])
            return None

        if len(self.cache) == self.cap:             # if max capacity
            lru_node = self.freq[self.lfu].pop_LRU()# pop regarles of a tie

            if lru_node is not None:                # remove from cache
                del self.cache[lru_node.key]        # cache is the one that tracks cap.

        node = Node(key, value)
        self.cache[key] = node
        self.freq[1].insert(node)
        self.lfu = 1

# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)