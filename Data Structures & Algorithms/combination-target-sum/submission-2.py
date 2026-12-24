class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        ans = []
        def dfs(i, comb, sm):
            if sm == target:
                ans.append(comb.copy())
            
            for j in range(i, len(nums)):
                if sm + nums[j] > target:
                    return
                comb.append(nums[j])
                dfs(j, comb, sm + nums[j])
                comb.pop()
            
        dfs(0, [], 0)
        return ans