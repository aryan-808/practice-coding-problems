class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        count = 0

        def solve(node):
            nonlocal count

            if node is None:
                return None

            left = solve(node.left)
            if left is not None:
                return left

            count += 1
            if count == k:
                return node.val

            return solve(node.right)

        return solve(root)