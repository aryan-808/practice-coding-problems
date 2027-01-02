class Solution:
    def secondHighest(self, s: str) -> int:
        s=sorted(set(s))
        res=[]
        for i in s:
            if i.isdigit():
                res.append(i)
        if len(res)==1 or len(res)==0 :
            return -1
        else:
            return int(res[-2])


        