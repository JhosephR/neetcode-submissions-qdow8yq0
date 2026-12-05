class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def numArrays(largest):
            arrays, sm = 1, 0
            for n in nums:
                sm += n
                if sm > largest:
                    arrays += 1
                    sm = n
            return arrays
        
        l, r = max(nums), sum(nums)
        ans = r
        while l <= r:
            m = l + (r - l) // 2
            if numArrays(m) <= k:
                ans = m
                r = m - 1
            else:
                l = m + 1
        return ans