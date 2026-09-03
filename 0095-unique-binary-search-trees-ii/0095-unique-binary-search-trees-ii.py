# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def generateTrees(self, n: int) -> List[Optional[TreeNode]]:
        def solve(l,r):
            if l > r:
                return [None]
            tree=[]
            for i in range(l,r+1):
                left=solve(l,i-1)
                right=solve(i+1,r)
                
                for leftTree in left:
                    for rightTree in right: #combines every left with every right
              
                        node=TreeNode(i)
                        node.left=leftTree
                        node.right=rightTree
                        tree.append(node)
            return tree
        return solve(1,n)