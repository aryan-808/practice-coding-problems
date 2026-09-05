class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def solve(node):
            if p.val<node.val and q.val<node.val:
                return solve(node.left)
            if p.val>node.val and q.val>node.val:
                return solve(node.right)
            else:
                return node
        return solve(root)