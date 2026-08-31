# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.ans=float("-inf")
        def solve(node):
            
            if node==None:
                return 0
            left=max(0,solve(node.left))
            right=max(0,solve(node.right))
            self.ans=max(self.ans,left+node.val+right)
            return max(left,right)+node.val
        solve(root)
        return self.ans

        