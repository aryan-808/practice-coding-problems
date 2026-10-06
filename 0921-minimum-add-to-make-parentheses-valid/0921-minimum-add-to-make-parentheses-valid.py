class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        q=[]
        c=0
        for i in range(len(s)):
            if s[i]=="(":
                q.append(s[i])
            else:
                if q:
                    e=q.pop()
                    if e=="(" and s[i]==")":
                        continue
                    else:
                        q.append(e)
                        q.append(s[i])
                else:
                    q.append(s[i])
        return max(len(q),c)
        