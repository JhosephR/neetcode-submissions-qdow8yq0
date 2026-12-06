class ListNode:
    def __init__(self, val=-1, next=None):
        self.val = val
        self.next = next

class MyCircularQueue:

    def __init__(self, k: int):
        self.front = None
        self.rear = None
        self.cap = k

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        new = ListNode(value)
        
        if not self.front:
            self.front = new
            self.rear = self.front
            self.rear.next = self.front
        else:
            self.rear.next = new
            self.rear.next.next = self.front
            self.rear = self.rear.next

        self.cap -= 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        
        if self.front == self.rear:
            self.front = None
            self.rear = None
        else:
            self.front = self.front.next
            self.rear.next = self.front

        self.cap += 1
        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1
        return self.front.val

    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        return self.rear.val

    def isEmpty(self) -> bool:
        return not self.front

    def isFull(self) -> bool:
        return self.cap == 0


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()