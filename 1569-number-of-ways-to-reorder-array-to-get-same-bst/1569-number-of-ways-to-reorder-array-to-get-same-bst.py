import math
class Solution:
    def numOfWays(self, nums: list[int]) -> int:
        m = (10**9) + 7
        def solve(nums):
            if len(nums) <= 1:
                return 1
                
            root = nums[0]
            n = len(nums)
            l, r = [], []
            for i in range(1, len(nums)):
                if nums[i] < root:
                    l.append(nums[i])
                else:
                    r.append(nums[i])
            x = solve(l)
            y = solve(r)
            a = len(l)
            z = math.comb(n - 1, a)
            return (x * y * z) % m
        return (solve(nums) - 1) % m
