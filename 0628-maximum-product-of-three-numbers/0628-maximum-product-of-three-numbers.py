class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        nums.sort()
        b=nums[-1]*nums[0]*nums[1]
        c=nums[-1]*nums[-2]*nums[-3]
        m=max(b,c)
        return m

                

        