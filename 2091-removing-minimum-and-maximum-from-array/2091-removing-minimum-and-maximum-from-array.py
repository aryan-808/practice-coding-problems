class Solution:
    def minimumDeletions(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        if len(nums)==1:
            return 1
        if len(nums)==2:
            return 2
        
        mn = nums.index(min(nums))
        mx = nums.index(max(nums))

        l = min(mn, mx)
        r = max(mn, mx)

        return min(
            r + 1,
            len(nums) - l,
            (l + 1) + (len(nums) - r)
        )
       