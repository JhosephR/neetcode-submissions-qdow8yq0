class MyCircularQueue:

    def __init__(self, k: int):
        self.cq = [-1] * k
        self.k = k
        self.f = 0
        self.r = 0
        self.e = 0

    def enQueue(self, value: int) -> bool:
        if self.cq[self.e] == -1:
            self.cq[self.e] = value
            self.e = (self.e + 1) % self.k
            self.r = (self.e - 1) % self.k
            return True
        return False

    def deQueue(self) -> bool:
        if self.cq[self.f] != - 1:
            self.cq[self.f] = -1
            self.f = (self.f + 1) % self.k
            return True
        return False

    def Front(self) -> int:
        return self.cq[self.f]

    def Rear(self) -> int:
        return self.cq[self.r]

    def isEmpty(self) -> bool:
        if self.e == self.f and self.cq[self.e] == -1:
            return True
        return False        

    def isFull(self) -> bool:
        if self.e == self.f and self.cq[self.e] != -1:
            return True
        return False


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()