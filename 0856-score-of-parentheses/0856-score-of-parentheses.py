class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        c=0
        x=0
        for i in range(len(s)):
            if s[i]=="(":
                c+=1
            else:
                c-=1
                if s[i-1]=="(":
                    x+=1<<c
        return x

        