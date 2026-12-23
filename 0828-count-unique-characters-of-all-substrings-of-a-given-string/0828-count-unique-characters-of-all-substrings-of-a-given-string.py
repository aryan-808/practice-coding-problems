class Solution:
    def uniqueLetterString(self, s: str) -> int:
        n=len(s)
        left={}
        right={}
        r=[0]*n # to store the next occurences
        x=0
        for i in range(len(s)-1,-1,-1):
            r[i]=right.get(s[i],n)
            right[s[i]]=i
        for i in range(len(s)):
            l=left.get(s[i],-1)
            x+=(i-l)*(r[i]-i)
            left[s[i]]=i
        return x
        
            
