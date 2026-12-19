class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        minHeap, curSpot, dropOffHeap, curPass = [], 0, [], 0
        for t in trips:
            heapq.heappush(minHeap, (t[1],t[2],t[0]))

        while minHeap:
            pickUp, destination, passengers = heapq.heappop(minHeap)
            
            curSpot = pickUp
            heapq.heappush(dropOffHeap, (destination, passengers))
            
            while dropOffHeap and curSpot >= dropOffHeap[0][0]:
                dest, passN = heapq.heappop(dropOffHeap)
                curPass -= passN

            curPass += passengers
            if curPass > capacity:
                return False
        return True