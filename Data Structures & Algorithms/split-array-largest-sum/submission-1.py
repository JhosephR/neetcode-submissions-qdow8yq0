class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def numSubArrays(largestSum):
            subArrays, sm = 1, 0
            for n in nums:
                sm += n
                if sm > largestSum:
                    sm = n
                    subArrays += 1
            print(subArrays)
            return subArrays
        
        l, r = max(nums), sum(nums)
        ans = r

        while l <= r:
            m = l + (r - l) // 2
            if numSubArrays(m) <= k:
                ans = m
                print(ans)
                r = m - 1
            else:
                l = m + 1
        return ans