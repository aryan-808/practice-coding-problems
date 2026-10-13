class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        nums=sorted(nums,key=lambda x:abs(x))
        t=0
        while nums:
            t+=(nums.pop())**2
            if nums:
                t-=(nums.pop(0))**2
        return t


        