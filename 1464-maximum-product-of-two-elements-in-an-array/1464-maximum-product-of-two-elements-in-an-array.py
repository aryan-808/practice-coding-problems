class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        f_largest,s_largest=float("-inf"),float("-inf")
        for a in range(0,len(nums)):
            if nums[a]>f_largest:
                s_largest=f_largest
                f_largest=nums[a]
            elif nums[a]>s_largest:
                s_largest=nums[a]
        return (f_largest -1 )*(s_largest -1)


        