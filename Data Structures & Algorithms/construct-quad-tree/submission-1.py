"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def quadTree(n, r, c):
            allSame = True
            for i in range(n):
                for j in range(n):
                    if grid[r][c] != grid[i + r][j + c]:
                        allSame = False
                        break
            
            if allSame:
                return Node(grid[r][c],True)

            n = n // 2
            topLeft = quadTree(n, r, c)
            topRight = quadTree(n, r, c + n)
            botLeft = quadTree(n, r + n, c)
            botRight = quadTree(n, r + n, c + n)

            return Node(1, False, topLeft, topRight, botLeft, botRight)
        return quadTree(len(grid), 0, 0)