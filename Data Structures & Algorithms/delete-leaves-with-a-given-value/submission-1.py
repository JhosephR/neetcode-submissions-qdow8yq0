# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        def dfs(node):
            if not node:
                return None

            left = dfs(node.left)
            right = dfs(node.right)

            if left and left.val == target:
                if not left.left and not left.right:
                    node.left = None
            if right and right.val == target:
                if not right.left and not right.right:
                    node.right = None

            return node
        
        root = dfs(root)
        if root.val == target and not root.left and not root.right:
            return None
        return root