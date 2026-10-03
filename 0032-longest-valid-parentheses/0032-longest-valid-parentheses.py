class Solution:
    def longestValidParentheses(self, s: str) -> int:
        # n=len(s)
        # maxi=0
        # stack=[-1]
        # for i in range(0,n):
        #     if s[i]=="(":                #  good in TC coz one pass but stack space
        #         stack.append(i)
        #     else:
        #         stack.pop()
        #         if stack:
        #             curr=i- stack[-1]
        #             maxi=max(maxi,curr)
        #         else:
        #             stack.append(i)
        # return maxi   

        a,b=0,0
        c=0
        n=len(s)
        for i in range(n):    # good in SC coz no stack space but 2 whole pases
            if s[i]=="(":
                a+=1
            if s[i]==")":
                b+=1
            if a==b:
                c=max(c,a+b)
            
            if b>a:
                a=0
                b=0
            
        p,q,r=0,0,0
        for i in range(n-1,-1,-1):
            if s[i]=="(":
                p+=1
            if s[i]==")":
                q+=1
            if q==p:
                r=max(r,p+q)
           
            if p>q:
                q=0
                p=0
            
        return max(r,c)
                  
