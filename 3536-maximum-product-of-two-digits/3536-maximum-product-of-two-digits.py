class Solution:
    def maxProduct(self, n: int) -> int:
        d=[]
        l=-1
        s=-1
        while n>0:
            x=n%10
            d.append(x)
            n=n//10      
        for i in range(0,len(d)):
            if d[i]>l:
                s=l
                l=d[i]
            elif d[i]>s :
                s=d[i]
        return l*s