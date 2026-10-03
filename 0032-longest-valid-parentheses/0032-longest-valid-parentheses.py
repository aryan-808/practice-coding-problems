class Solution:
    def longestValidParentheses(self, s: str) -> int:
        n=len(s)
        maxi=0
        stack=[-1]
        for i in range(0,n):
            if s[i]=="(":
                stack.append(i)
            else:
                stack.pop()
                if stack:
                    curr=i- stack[-1]
                    maxi=max(maxi,curr)
                else:
                    stack.append(i)
        return maxi    