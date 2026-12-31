class Solution:
    def partition(self, s: str) -> List[List[str]]:
        stack, ans = [], []

        def dfs(i):
            if i == len(s):
                ans.append(stack.copy())
                return

            for j in range(i, len(s)):
                if self.isPalindrome(s, i, j):
                    stack.append(s[i:j+1])
                    dfs(j + 1)
                    stack.pop()

        dfs(0)
        return ans

    def isPalindrome(self, s, l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True