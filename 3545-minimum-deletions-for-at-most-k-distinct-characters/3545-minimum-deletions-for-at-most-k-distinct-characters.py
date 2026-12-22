class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        has={}
        for i in range(len(s)):
            has[s[i]]=has.get(s[i],0)+1

        has1=sorted(has.items(),key=lambda x:x[1])
        d=len(has)-k
        if d<=0:
            return 0
        return sum(x[1] for x in has1[:d])
            

        