class Solution:
    def minMoves(self, nums: List[int]) -> int:
        a=max(nums)
        res=0
        for i in range(len(nums)):
            res+=(a-nums[i])
        return res
        