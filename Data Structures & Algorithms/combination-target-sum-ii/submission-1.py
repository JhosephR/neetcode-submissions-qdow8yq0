class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        ans = []
        def dfs(i, comb, sm):
            if sm == target:
                ans.append(comb.copy())
                return

            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j-1]:
                    continue
                if sm + candidates[j] > target:
                    return
                comb.append(candidates[j])
                dfs(j + 1, comb, sm + candidates[j])
                comb.pop()
        dfs(0, [], 0)
        return ans