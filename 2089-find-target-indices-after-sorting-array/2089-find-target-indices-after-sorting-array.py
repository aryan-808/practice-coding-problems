class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        res=[]
        nums=sorted(nums)
        for i in range(len(nums)):
            if nums[i]==target:
                res.append(i)
        return res
        