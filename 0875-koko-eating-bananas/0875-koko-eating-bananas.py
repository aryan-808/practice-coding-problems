class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        a=len(piles)
        l=1
        u=max(piles)
        n=u
        while l<=u:
            m=(l+u)//2
            c=0
            for i in range(0,a):
                x=(piles[i] + m - 1) // m
                c+=x
            if c<=h:
                n=m
                u=m-1
            else:
                l=m+1
        return n






        