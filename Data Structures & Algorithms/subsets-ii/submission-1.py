class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []

        def dfs(i, perm):
            ans.append(perm.copy())

            for j in range(i, len(nums)):
                if j > i and nums[j] == nums[j-1]:
                    continue
                perm.append(nums[j])
                dfs(j + 1, perm)

                perm.pop()
        dfs(0, [])
        return ans