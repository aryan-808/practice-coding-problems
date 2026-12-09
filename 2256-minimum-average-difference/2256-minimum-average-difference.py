class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        arr=[]
        n=len(nums)
        t=sum(nums)
        left=0
        right=0
        m=float("inf")
        p=0
        for i in range(len(nums)):
            left+=nums[i]
            right=t-left
            a=left// (i + 1) 
            y=0 if n-1==i else right//(n-i-1)
            x=abs(a-y)
            if x<m:
                m=x
                p=i
        return p