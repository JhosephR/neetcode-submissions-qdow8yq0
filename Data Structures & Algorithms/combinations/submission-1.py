class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        ans = []

        def dfs(i, comb):
            if len(comb) == k:
                ans.append(comb.copy())
                return
            
            for j in range(i, n + 1):
                comb.append(j)
                dfs(j + 1, comb)
                comb.pop()

        dfs(1,[])
        return ans