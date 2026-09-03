#we always nedd smaller odd number coz odd no. will only change the paity
# e-e=o
# o-o=e
# e-o=o
# o-e=o
class Solution:
    def uniformArray(self, nums1: list[int]) -> bool:
        nums1=sorted(nums1)
        m=min(nums1)
        if m%2==1:
            return True
        for i in range(len(nums1)):
            if nums1[i]%2==1:
                return False
        return True
        