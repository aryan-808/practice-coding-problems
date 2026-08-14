class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        has={}
        l=0
        res=0
        for i in range(0,len(s)):
            has[s[i]]=has.get(s[i],0)+1

            while has[s[i]]>2:
                has[s[l]]-=1
                l+=1

            res=max(res,i-l+1)
        return res        

            





        