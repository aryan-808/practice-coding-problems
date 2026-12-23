# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        a=0
        def solve(node):
            nonlocal a
            if node is None:
                return 0
            l=solve(node.left)
            r=solve(node.right)
            a=max(a,l+r)
            return 1+max(l,r)
        solve(root)
        return a

            

            
            
        