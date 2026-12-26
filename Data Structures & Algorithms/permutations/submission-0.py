class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []

        def dfs(perm, seen):
            if len(perm) == len(nums):
                ans.append(perm.copy())
                return 

            for n in nums:
                if n in seen:
                    continue
                perm.append(n)
                seen.add(n)
                dfs(perm, seen)

                perm.pop()
                seen.remove(n)
        dfs([], set())
        return ans