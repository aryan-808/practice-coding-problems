from typing import List

class Solution:
    def low(self, nums, target):
        n = len(nums)
        l, h = 0, n - 1
        lb = -1

        while l <= h:
            m = (l + h) // 2

            if nums[m] >= target:
                lb = m
                h = m - 1
            else:
                l = m + 1

        if lb == -1 or nums[lb] != target:
            return -1
        return lb

    def up(self, nums, target):
        n = len(nums)
        l, h = 0, n - 1
        hb = -1

        while l <= h:
            m = (l + h) // 2

            if nums[m] <= target:
                hb = m
                l = m + 1
            else:
                h = m - 1

        if hb == -1 or nums[hb] != target:
            return -1
        return hb

    def searchRange(self, nums: List[int], target: int) -> List[int]:
        lb = self.low(nums, target)
        if lb == -1:
            return [-1, -1]

        hb = self.up(nums, target)
        return [lb, hb]