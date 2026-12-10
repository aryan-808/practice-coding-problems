class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        has={}
        for  i in range(len(nums)):
            has[nums[i]]=i
        for a,b in operations:
            ind=has[a]
            nums[ind]=b
            del has[a]
            has[b]=ind

        return nums
