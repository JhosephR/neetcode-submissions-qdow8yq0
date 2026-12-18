class Solution:
    def reorganizeString(self, s: str) -> str:
        available, onHold, ans, = [], None, []
        freq = {}

        for c in s:
            freq[c] = 1 + freq.get(c, 0)

        for c, f in freq.items():
            heapq.heappush(available,(-f, c))
        
        while available or onHold:
            if onHold and not available:
                return ""

            f, c = heapq.heappop(available)
            ans.append(c)
            f += 1

            if onHold:
                heapq.heappush(available, onHold)
                onHold = None

            if f:
                onHold = (f, c)
        return "".join(ans)