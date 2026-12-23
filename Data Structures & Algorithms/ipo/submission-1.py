class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        minCapital = []     # (capital, profit)
        for c, p in zip(capital, profits):
            heapq.heappush(minCapital, (c,p))

        maxProfit = []      # (profit)
        for i in range(k):
            while minCapital and minCapital[0][0] <= w:
                c, p = heapq.heappop(minCapital)
                heapq.heappush_max(maxProfit, p)

            if not maxProfit:
                break
            
            w += heapq.heappop_max(maxProfit)
        return w