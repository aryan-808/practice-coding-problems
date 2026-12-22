class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        has={}
        for i in range(len(s)):
            has[s[i]]=has.get(s[i],0)+1

        has1=sorted(has.values())
        d=len(has)-k
        if d<=0:
            return 0
        else:
            return sum(has1[:d])
            

        