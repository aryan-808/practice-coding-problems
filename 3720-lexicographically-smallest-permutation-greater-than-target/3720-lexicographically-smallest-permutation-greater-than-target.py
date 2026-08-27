class Solution:
    def lexGreaterPermutation(self, s: str, target: str) -> str:
        n=len(s)
        count=[0]*26
        for ch in s:
            count[ord(ch)-ord("a")]+=1
        def can_equal(count,suffix):
            l=[]
            for i in range(25,-1,-1):
                if count[i]==0:
                    continue
                l.append(chr(i+ord("a"))*count[i])
            l="".join(l)
            return l>suffix
        ans=[]
        for i in range(n):
            t=ord(target[i])-ord("a")
            for c in range(26):
                if count[c]==0:
                    continue
                ch=chr(c+ord("a"))
                if c<t:
                    continue
                count[c]-=1
                if c>t:
                    ans.append(ch)
                    for j in range(26):
                        ans.append(chr(j+ord("a"))*count[j])
                    return "".join(ans)
                if can_equal(count,target[i+1:]):
                    ans.append(ch)
                    break
                count[c]+=1
            else:
                return ""
        result="".join(ans)
        if result<target:
            return result
        return ""