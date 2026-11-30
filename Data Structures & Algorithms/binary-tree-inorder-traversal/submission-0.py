# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        tree = []
        def iot(node):
            if not node:
                return

            iot(node.left)
            tree.append(node.val)
            iot(node.right)
            
            return node
        iot(root)
        return tree