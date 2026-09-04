class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def solve(node):
            if p.val<node.val and q.val<node.val:
                left=solve(node.left)
                return left
            if p.val>node.val and q.val>node.val:
                right=solve(node.right)
                return right
            else:
                return node
        return solve(root)