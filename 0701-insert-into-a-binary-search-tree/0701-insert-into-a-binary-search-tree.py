# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        def solve(node):
            if node==None:
                new=TreeNode(val)
                return new
            if node.val>val:
                left=solve(node.left)
                node.left=left
            else:
                right=solve(node.right)
                node.right=right
            return node
        return solve(root) 