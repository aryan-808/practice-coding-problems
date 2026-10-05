class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        c=0 #depth
        x=0 #result
        for i in range(len(s)):
            if s[i]=="(":
                c+=1
            else:
                c-=1
                if s[i-1]=="(":
                    x+=2**c
        return x

        