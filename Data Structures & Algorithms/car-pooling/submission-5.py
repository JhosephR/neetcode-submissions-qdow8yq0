class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips.sort(key=lambda t: t[1])
        endHeap = []
        curPass = 0

        for numPass, start, end in trips:
            while endHeap and start >= endHeap[0][0]:
                curPass -= endHeap[0][1]
                heapq.heappop(endHeap)

            curPass += numPass
            if curPass > capacity:
                return False
            
            heapq.heappush(endHeap, (end, numPass))
        return True
