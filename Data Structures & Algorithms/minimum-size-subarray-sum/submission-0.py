class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l, r, ans = 0, 0, float('inf')
        n = len(nums)
        sm = 0
        
        while l <= r and r < n:
            sm += nums[r]
            while l <= r and sm >= target:
                ans = min(ans, r - l + 1)
                sm -= nums[l]
                l += 1
            else:
                r += 1
        return 0 if ans == float('inf') else ans