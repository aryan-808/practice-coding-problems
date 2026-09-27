class Solution:
    def reverseParentheses(self, s: str) -> str:
        m=len(s)
        door=[0]*m
        stack=[]
        for i in range(m):
            if s[i]=="(":
                stack.append(i)
            elif s[i]==")":
                j=stack.pop()
                door[i]=j
                door[j]=i
        flag=1
        res=[]
        i=0
        while 0<=i<m:
            if s[i]=="(" or s[i]==")":
                i=door[i]
                flag=-flag
            else:
                res.append(s[i])
            i+=flag
        return "".join(res)
            

        