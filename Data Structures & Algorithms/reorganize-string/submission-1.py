class Solution:
    def reorganizeString(self, s: str) -> str:
        available, onHold, ans, = [], None, ""
        freq = {}
        
        for c in s:
            freq[c] = 1 + freq.get(c, 0)

        for c, f in freq.items():
            heapq.heappush(available,(-f, c))
        
        while len(ans) < len(s):
            f, c = heapq.heappop(available)
            ans += c
            f += 1

            if onHold:
                heapq.heappush(available, onHold)
                onHold = None

            if f:
                onHold = (f, c)

            if onHold and not available:
                return ""
        return ans