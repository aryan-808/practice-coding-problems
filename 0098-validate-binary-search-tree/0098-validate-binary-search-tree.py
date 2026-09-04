# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def solve(node,low,high):
            if node==None:
                return True
            if not low<node.val<high:
                return False
            left=solve(node.left,low,node.val)
            if left==False:
                return False
            right=solve(node.right,node.val,high)
            if right==False:
                return False
            return True
        return solve(root,float("-inf"),float("inf"))
        