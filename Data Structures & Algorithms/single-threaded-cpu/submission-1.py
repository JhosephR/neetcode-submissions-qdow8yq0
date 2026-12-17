class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        shortestTime = []
        available = []

        for i, t in enumerate(tasks):
            heapq.heappush(shortestTime, (t[0], t[1], i))

        time = 0
        processEnd = 0
        ans = []

        while shortestTime or available:
            if available:
                p, i = heapq.heappop(available)
                time += p
                ans.append(i)
            
            while shortestTime and shortestTime[0][0] <= time:
                t, p, i = heapq.heappop(shortestTime)
                heapq.heappush(available, (p, i))

            if not available and shortestTime:
                time = shortestTime[0][0]
        return ans