class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        ans=[]
        total=0
        for i in range(len(s)):
            if s[i]=="(":
                if total>0:
                    ans.append(s[i])
                total+=1
            else:
                total-=1
                if total:
                    ans.append(s[i])
        return "".join(ans)