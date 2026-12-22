class MedianFinder:

    def __init__(self):
        # divide stream into two heaps to keep it sorted
        self.small, self.large = [], [] #maxHeap, minHeap

    def addNum(self, num: int) -> None:
        if self.large and num > self.large[0]:      # is num > large?
            heapq.heappush(self.large, num)
        else:
            heapq.heappush_max(self.small, num)     # is num <= small?

        if len(self.small) > len(self.large) + 1:   # if unbalanced
            heapq.heappush(self.large, heapq.heappop_max(self.small))
        elif len(self.large) > len(self.small) + 1:
            heapq.heappush_max(self.small, heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return self.small[0]
        elif len(self.large) > len(self.small):
            return self.large[0]
        return (self.small[0] + self.large[0]) / 2
        