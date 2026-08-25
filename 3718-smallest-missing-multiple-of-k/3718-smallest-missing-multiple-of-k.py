class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        x=1
        for i in range(1,1000):
            x=k*i
            if x not in nums:
                return x


        