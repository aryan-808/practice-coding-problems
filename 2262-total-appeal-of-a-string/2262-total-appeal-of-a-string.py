class Solution:
    def appealSum(self, s: str) -> int:
        n=len(s)
        ans={}
        x=0
        for i in range(len(s)):
            left=ans.get(s[i],-1)
            x+=(i-left)*(n-i)
            ans[s[i]]=i
        return x