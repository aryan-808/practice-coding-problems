class Solution:
    def myAtoi(self, s: str) -> int:
        
        s=s.lstrip()
        if len(s)==0:
            return 0
        mpos=(2**31)-1
        mneg=-(2**31)
        sign=-1 if s[0]=="-" else 1
        ans=0
        x=["0","1","2","3","4","5","6","7","8","9"]
        q=1 if s[0] in ["-","+"] else 0
        for  i in range(q,len(s)):
            if s[i]=="":
                continue
            elif s[i] in x:
                ans=ans*10 +int(s[i])
            elif s[i] not in x:
                break
        x=sign*ans
        if mpos<x:
            return mpos
        if mneg>x:
            return mneg
        return x

            
        