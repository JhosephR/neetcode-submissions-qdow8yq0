class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack, ans = [], []

        def dfs(openN, closeN):
            if openN == closeN == n:
                ans.append("".join(stack))
                return
            
            if openN < n:
                stack.append("(")
                dfs(openN + 1, closeN)
                stack.pop()
                
            if closeN < openN:
                stack.append(")")
                dfs(openN, closeN + 1)
                stack.pop()
        dfs(0,0)
        return ans