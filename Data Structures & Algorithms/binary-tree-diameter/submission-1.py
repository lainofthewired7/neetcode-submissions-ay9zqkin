# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        maxDiameter = 0

        def dfs(node):

            nonlocal maxDiameter

            if not node:
                return 0

            left = 0
            right = 0

            if node.left:
                left = 1 + dfs(node.left)
            if node.right:
                right = 1 + dfs(node.right)
            
            diameter = right + left
            maxDiameter = max(diameter, maxDiameter)
            
            return max(left, right)

        dfs(root)
        
        return maxDiameter