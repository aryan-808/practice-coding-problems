class Solution:
    def averageOfSubtree(self, root: TreeNode) -> int:
        res=0
        def solve(node):
            nonlocal res
            if node==None:
                return (0,0)
            left=solve(node.left)
            right=solve(node.right)
            curr_sum=node.val+left[0]+right[0]
            curr_count=1+left[1]+right[1]
            if curr_sum//curr_count ==node.val:
                res+=1
            return (curr_sum,curr_count)
        solve(root)
        return res


            
        