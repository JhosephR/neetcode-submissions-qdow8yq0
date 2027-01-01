class Solution:
    MAP = {"2":"abc", "3":"def", "4":"ghi", "5":"jkl", "6":"mno", "7":"pqrs", "8":"tuv", "9":"wxyz"}

    def letterCombinations(self, digits: str) -> List[str]:
        ans = []

        if not digits:
            return ans

        def dfs(i, comb):
            if i == len(digits):
                ans.append("".join(comb))
                return
                
            for c in self.MAP[digits[i]]:
                comb.append(c)
                dfs(i + 1, comb)
                comb.pop()

        dfs(0, [])
        return ans