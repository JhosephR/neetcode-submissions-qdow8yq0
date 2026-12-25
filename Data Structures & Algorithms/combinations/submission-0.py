class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        nums = [num for num in range(1,n + 1)]
        ans = []

        def dfs(i, comb):
            if len(comb) == k:
                ans.append(comb.copy())
                return
            
            for j in range(i, len(nums)):
                comb.append(nums[j])
                dfs(j + 1, comb)
                comb.pop()

        dfs(0,[])
        return ans