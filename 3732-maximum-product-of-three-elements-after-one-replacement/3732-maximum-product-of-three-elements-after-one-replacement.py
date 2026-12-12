class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n=len(nums)
        nums=[abs(x) for x in nums]
        nums.sort()
        return (10**5)*(nums[-1]*nums[-2])

        
        
