class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def numBoats(cap):
            boats, sm = 1, 0
            for w in weights:
                sm += w
                if sm > cap:
                    boats += 1
                    sm = w
            return boats
        
        l, r = max(weights), sum(weights)
        ans = r
        while l <= r:
            m = l + (r - l) // 2
            if numBoats(m) <= days:
                ans = m
                r = m - 1
            else:
                l = m + 1
        return ans