class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        c=0
        l=0
        d=-1
        n=len(nums)
        t=sum(nums)
        a=t-x
        if a<0:
            return -1
        if a==0:
            return n
        for i in range(0,len(nums)):
            c+=nums[i]
            while c>a:
                c-=nums[l]
                l+=1
            if c==a:
                d=max(d,i-l+1)
                
        if d==-1:
            return -1
        return n-d



