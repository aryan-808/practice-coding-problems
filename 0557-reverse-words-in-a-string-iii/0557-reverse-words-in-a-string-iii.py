class Solution:
    def reverseWords(self, s: str) -> str:
        res=[]
        a=0
        for i in range(len(s)):
            if s[i]==" ":
                x=s[a:i]
                res.append(x[::-1])
                res.append(" ")
                a=i+1
            if i==len(s)-1:
                x=s[a:i+1]
                res.append(x[::-1])
        return "".join(res)


        