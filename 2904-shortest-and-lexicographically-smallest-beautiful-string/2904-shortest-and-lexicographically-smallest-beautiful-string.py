class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        l,r,ones=0,0,0
        res=""
        while r<len(s):
            if s[r]=="1":
                ones+=1
            while ones>k:
                if s[l]=="1":
                    ones-=1
                l+=1
            while ones==k and s[l]=="0":
                l+=1
            if ones==k:
                curr=s[l:r+1]
                if res=="":
                    res=curr
                elif len(curr)<len(res):
                    res=curr
                elif len(curr) == len(res) and curr < res:
                    res = curr
            r+=1
        return res