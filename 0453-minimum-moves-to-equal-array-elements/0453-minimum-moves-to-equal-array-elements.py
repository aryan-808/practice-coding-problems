class Solution:
    def minMoves(self, nums: list[int]) -> int:
        x=min(nums)
        y=0
        for i in range(len(nums)):
            y+=(nums[i]-x)
        return y
                
            