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
            return -1001, -1001
        
        # Return max down one path, and the max total from that node
        leftSP, leftMax = self.dfs(root.left)
        rightSP, rightMax = self.dfs(root.right)

        maxSP = max(leftSP, rightSP) + root.val
        maxTotal = max(leftMax + root.val + rightMax, leftMax, rightMax, leftMax + root.val, root.val + rightMax, root.val)

        return maxSP + root.val, maxTotal
