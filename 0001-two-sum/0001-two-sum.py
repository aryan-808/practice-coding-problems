class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        has={}
        for i in nums:
            x=target-i
            if x in has:
                return [has[x],i]
            has[i]=i
        