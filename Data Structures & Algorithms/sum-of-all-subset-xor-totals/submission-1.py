class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        total = 0
        for n in nums:
            total |= n
        return total * 2 ** (len(nums) - 1)