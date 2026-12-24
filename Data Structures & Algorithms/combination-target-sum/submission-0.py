class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []

        def dfs(i, combination, sm):
            if sm == target:
                ans.append(combination.copy())
                return

            if i >= len(nums) or sm > target:
                return

            combination.append(nums[i])
            dfs(i, combination, sm + nums[i])

            combination.pop()
            dfs(i + 1, combination, sm)
        
        dfs(0, [], 0)
        return ans