# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if not node:
                return [0, 0]

            left = dfs(node.left)
            right = dfs(node.right)

            withRoot = node.val + left[1] + right[1]  # add parent + each max of both grand children
            withoutRoot = max(left) + max(right)      # add max of both children and grand children

            return [withRoot, withoutRoot]
        return max(dfs(root))