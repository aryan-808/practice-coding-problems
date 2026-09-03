# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count=0
        def solve(node):
            nonlocal count
            if node==None:
                return None
            left=solve(node.left)
            if left!=None:
                return left
            count+=1
            if count==k:
                return node.val
            right=solve(node.right)
            return right
            
        return solve(root)
            
            

        