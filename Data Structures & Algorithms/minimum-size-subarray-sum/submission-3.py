class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = sm = 0
        ans = float('inf')
        
        for r in range(len(nums)):
            sm += nums[r]
            while sm >= target:
                ans = min(ans, r - l + 1)
                sm -= nums[l]
                l += 1
        return 0 if ans == float('inf') else ans