class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        arr=[0]
        c=0
        for i in range(len(gain)):
            c+=gain[i]
            arr.append(c)
        x=max(arr)
        return x
        