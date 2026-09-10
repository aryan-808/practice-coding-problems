class Solution:
    def averageOfSubtree(self, root: TreeNode) -> int:
        res=0
        def solve(node):
            nonlocal res
            if node==None:
                return (0,0)
            left_sum,left_count=solve(node.left)
            right_sum,right_count=solve(node.right)
            curr_sum=node.val+left_sum+right_sum
            curr_count=1+left_count+right_count
            if curr_sum//curr_count ==node.val:
                res+=1
            return (curr_sum,curr_count)
        solve(root)
        return res


            
        