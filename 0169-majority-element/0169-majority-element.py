class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        has = {}
        n = len(nums)
        for i in range(len(nums)):
            has[nums[i]] = has.get(nums[i], 0) + 1
            if has[nums[i]] > n // 2:
                return nums[i]











        # n=len(nums)
        # nums.sort()
        # return nums[n//2]







        