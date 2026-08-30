# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter=0
        def solve(node):
            
            if node==None:
                return 0
            left_side=solve(node.left)
            right_side=solve(node.right)
            d=left_side+right_side
            self.diameter=max(self.diameter,d)
            return 1+max(left_side,right_side)

        solve(root)
        return self.diameter