class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        t=0
        m=float("-inf")
        for i in range(0,len(nums)):
            t+=nums[i]
            m=max(m,t)
            if t<0:
                t=0
        return m        