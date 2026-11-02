class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        n=len(nums)
        nums=sorted(nums)
        if n>1:
            x=(n//2)
        else:
            x=0
        q=nums[x]
        res=0
        for i in range(len(nums)):
            res+=abs(q-nums[i])
        return res
