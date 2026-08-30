class Solution:
    def minimumDeletions(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        if len(nums)==1:
            return 1
        if len(nums)==2:
            return 2
        x=len(nums)
        arr=sorted(nums[:])
        a=arr[-1]
        b=arr[0]
        for i in range(0,len(nums)):
            if a==nums[i]:
                m=i
            if b==nums[i]:
                n=i
        l = min(m, n)
        r = max(m, n)
        return min(r+1,x-l,l+1+x-r)
#easy one

        