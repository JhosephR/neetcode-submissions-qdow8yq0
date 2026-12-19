class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        maxHeap, ans = [], []
        for f, c in [(a,'a'),(b,'b'),(c,'c')]:
            if f:
                heapq.heappush(maxHeap, (-f,c))

        while maxHeap:
            f, c = heapq.heappop(maxHeap)
            if len(ans) > 1 and ans[-1] == ans[-2] == c:
                if not maxHeap:
                    break
                f2, c2 = heapq.heappop(maxHeap)
                ans.append(c2)
                f2 += 1
                if f2:
                    heapq.heappush(maxHeap, (f2, c2))
                heapq.heappush(maxHeap, (f, c)) # add back the most freq chr
            else:
                ans.append(c)
                f += 1
                if f:
                    heapq.heappush(maxHeap, (f, c))
        return "".join(ans)