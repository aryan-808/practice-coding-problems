class Solution:
    def countCommas(self, n: int) -> int:
  
        ans=0
        k=1
        while 10**(3*k) <=n:
            l=10**(3*k)
            r=min(n,10**(3*(k+1))-1)
            ans+=(r-l+1)*k
            k+=1
        return ans