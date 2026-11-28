class Solution:
    def canAliceWin(self, n: int) -> bool:
        a=10
        b=9
        while n>=0:
            if (n-a)>=0:
                n=n-a
            else:
                return False
            if (n-b)>=0:
                n=n-b
            else:
                return True
            a-=2
            b-=2


        
        