class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        stack, ans = [], []

        if not digits:
            return ans
            
        mp = {"2":"abc", "3":"def", "4":"ghi", "5":"jkl", "6":"mno", "7":"pqrs", "8":"tuv", "9":"wxyz"}

        def dfs(i, comb):
            if i == len(digits):
                ans.append("".join(comb))
                return
                
            for j in range(len(mp[digits[i]])):
                comb.append(mp[digits[i]][j])
                dfs(i + 1, comb)
                comb.pop()

        dfs(0, [])
        return ans