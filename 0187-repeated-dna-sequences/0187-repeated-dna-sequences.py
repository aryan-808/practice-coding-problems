class Solution:
    def findRepeatedDnaSequences(self, s: str) -> list[str]:
        l=0
        r=l+10
        n=len(s)
        has={}
        res=[]
        while r<=n:
            arr=s[l:r]
            has[arr]=has.get(arr,0)+1
            r+=1
            l+=1
            if has[arr]==2:
                res.append(arr)
        return res

