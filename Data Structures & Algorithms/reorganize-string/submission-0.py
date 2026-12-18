class Solution:
    def reorganizeString(self, s: str) -> str:
        available, onHold, ans, = [], deque(), ""
        freq = {}
        for c in s:
            freq[c] = 1 + freq.get(c, 0)

        for c, f in freq.items():
            heapq.heappush(available,(-f, c))
        print(available)
        while len(ans) < len(s):
            f, c = heapq.heappop(available)
            ans += c
            f += 1
            if f:
                onHold.append((f, c))

            if onHold and onHold[0] != (f, c):
                heapq.heappush(available, onHold.popleft())

            if onHold and not available:
                return ""
        print(available, onHold)
        return ans