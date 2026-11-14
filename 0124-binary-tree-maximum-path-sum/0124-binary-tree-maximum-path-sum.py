# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        maxi=float("-inf")
        def solve(node):
            nonlocal maxi
            if node ==None:
                return 0
            left=max(0,solve(node.left))
            right=max(0,solve(node.right))
            if not right:
                right=0
            maxi=max(maxi,left+node.val+right)
            return node.val+max(left,right)
        solve(root)
        return maxi
        
            
        