# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        def solve(node,key):
            if node==None:
                return None
            elif node.val>key:
                node.left=solve(node.left,key)
            elif node.val<key:
                node.right=solve(node.right,key)
            else:
                if node.left==None:
                    return node.right
                elif node.right==None:
                    return node.left
                def fifi(node):
                    while node.left:
                        node=node.left
                    return node
                s=fifi(node.right)
                node.val=s.val
                node.right=solve(node.right,s.val)
            return node
        return solve(root,key)


        