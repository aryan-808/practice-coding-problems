class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        nums=set(nums)
        for i in nums:
            x=int(str(i)[::-1])
            if i>9:
                if x not in nums:
                    return i
        return -1