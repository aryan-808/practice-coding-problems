from collections import Counter

class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        def solve(k):
            MOD, BASE = (1 << 61) - 1, 1315423911
            power = pow(BASE, k - 1, MOD)
            h = 0
            for i in range(k):
                h = (h * BASE + nums[i]) % MOD
            
            counts = Counter([h])
            for i in range(k, len(nums)):
                h = ((h - nums[i - k] * power) * BASE + nums[i]) % MOD
                counts[h] += 1
            return 1 in counts.values()

        l = 1
        r = len(nums)
        x = r
        while l <= r:
            m = (l + r) // 2
            if solve(m):
                x = m
                r = m - 1
            else:
                l = m + 1
        return x
