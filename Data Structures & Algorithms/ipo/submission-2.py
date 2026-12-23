class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        minCapital = sorted(zip(capital, profits))    # (capital, profit)
        maxProfit = []      # (profit)
        i = 0

        for _ in range(k):
            while i < len(minCapital) and minCapital[i][0] <= w:
                heapq.heappush_max(maxProfit, minCapital[i][1])
                i += 1

            if not maxProfit:
                break
            
            w += heapq.heappop_max(maxProfit)
        return w