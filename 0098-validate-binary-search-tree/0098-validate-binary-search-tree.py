# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        prev=float("-inf")
        def solve(node):
            nonlocal prev
            if node==None:
                return True
            left=solve(node.left)
            if left is False:
                return False
            if node.val<=prev:
                return False
            prev=node.val
            right=solve(node.right)
            if right is False:
                return False
            
            
            return True
        return solve(root)
        