class Solution:
    def checkDivisibility(self, n: int) -> bool:
        if n==0:
            return True
        x,y=0,1
        a=n
        while n>0:
            x+=int(n%10)
            y*=int(n%10)
            n=n//10


        if a % (x+y)==0:
            return True
        else:
            return False

        