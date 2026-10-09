class Solution:
    def minInsertions(self, s: str) -> int:
        t=0
        ans=0
        i=0
        while i<len(s):
            if s[i]=="(":
                t+=1
                i+=1
            else:
                if i+1<len(s) and s[i+1]==")":
                    i+=2
                else:
                    ans+=1
                    i+=1
                if t:
                    t-=1
                else:
                    ans+=1
        return ans+t*2