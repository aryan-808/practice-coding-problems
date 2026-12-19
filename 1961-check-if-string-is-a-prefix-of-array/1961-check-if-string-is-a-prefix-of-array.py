class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n=len(s)
        i=0
        for x in words:
            for a in x:
                if i<n and s[i]==a:
                    i+=1
                else:
                    return False
            if i==n:
                return True
        return False


        

        