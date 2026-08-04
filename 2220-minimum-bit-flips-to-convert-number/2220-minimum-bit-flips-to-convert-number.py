class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:

        res=start^goal
        c=0
        for i in range(0,32):
            if res & (1<<i):
                c+=1
        return c
