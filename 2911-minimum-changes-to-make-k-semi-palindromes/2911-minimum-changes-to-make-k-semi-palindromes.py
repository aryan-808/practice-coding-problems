from functools import cache
class Solution:
    def minimumChanges(self, s: str, k: int) -> int:
        n=len(s)
        @cache
        def getcost(a,b):
            ln=b-a+1
            mincost=float("inf")
            for i in range(1,ln):
                if ln%i!=0:
                    continue
                coat=0
                for j in range(i):
                    l=j+a
                    r=l+((ln//i)-1)*i
                    while l<r:
                        if s[l]!=s[r]:
                            coat+=1
                        l+=i
                        r-=i
                mincost=min(coat,mincost)
            return mincost
        @cache
        def solve(s,q,k):
            if k==0:
                if q==len(s):
                    return 0
                return float("inf")
            if k>n//2:
                return float("inf")
            mincost=float("inf")
            for i in range(q+1,len(s)):
                rem=solve(s,i+1,k-1)
                if rem==float("inf"):
                    continue
                mincost=min(mincost,getcost(q,i)+rem)
            return mincost
        return solve(s,0,k)   