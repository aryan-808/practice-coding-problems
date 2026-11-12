class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        a,b,c=1,1,1
        for i in range(1,len(nums)):
            if nums[i]>nums[i-1]:
                a+=1
                b=1
            elif nums[i]<nums[i-1]:
                b+=1
                a=1
            else:
                b=a=1
            c=max(a,b,c)
        return c 



        