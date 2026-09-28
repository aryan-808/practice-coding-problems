class Solution:
    def maxDepth(self, s: str) -> int:
        ans=0
        res=0
        for i in range(len(s)):
            if s[i]=="(":
                ans+=1
                res=max(res,ans)
            if s[i]==")":
                ans-=1
        return res