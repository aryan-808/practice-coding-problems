class Solution:
    def maxDepth(self, s: str) -> int:
        # ans=0
        # res=0
        # for i in range(len(s)):
        #     if s[i]=="(":
        #         ans+=1
        #         res=max(res,ans)
        #     if s[i]==")":
        #         ans-=1
        # return res
        res=0
        p=0
        for i in range(len(s)):
            p+=((s[i]=="(")-(s[i]==")"))
            res=max(res,p)
        return res