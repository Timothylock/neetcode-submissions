# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        _, res = self.dfs(root)
        return res
        


    def dfs(self, root):
        if root is None:
            return 0, 0
        
        # Return max down one path, and the max total from that node
        leftSP, leftMax = self.dfs(root.left)
        rightSP, rightMax = self.dfs(root.right)

        # Ignore any negative paths. We zero it out to not include it
        leftSP = max(leftSP, 0)
        rightSP = max(rightSP, 0)
        leftMax = max(leftMax, 0)
        rightMax = max(rightMax, 0)

        return max(leftSP, rightSP) + root.val, max(leftMax + root.val + rightMax, leftMax, rightMax)
