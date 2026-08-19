class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        a=len(g)
        b=len(s)
        s=sorted(s)
        g=sorted(g)
        l,r,c=0,0,0
        while l<a and r<b:
            if g[l]<=s[r]:
                c+=1
                l+=1
            r+=1

        return c

        