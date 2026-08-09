class Solution:
    def bt(self,i,t,subset,res,nums,k):
        if t==0:
            res.append(subset[:])
            return

        if t<0:
            return
        if i>=len(nums):
            return
        for j in range(i,len(nums)):
            if j>i and  nums[j]==nums[j-1]:
                continue

            subset.append(nums[j])
            s=t-nums[j]
            self.bt(j+1,s,subset,res,nums,k)
            subset.pop()
                


    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res=[]
        candidates.sort()
        self.bt(0, target, [], res, candidates, target)
        return res
        