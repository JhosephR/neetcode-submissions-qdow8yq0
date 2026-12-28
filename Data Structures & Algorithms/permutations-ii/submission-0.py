class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []

        def dfs(perm, freq):
            if len(perm) == len(nums):
                ans.append(perm.copy())
                return
            
            for n in freq:
                if freq[n] <= 0:
                    continue
                perm.append(n)
                freq[n] -= 1
                dfs(perm, freq)

                perm.pop()
                freq[n] += 1
        dfs([], Counter(nums))
        return ans