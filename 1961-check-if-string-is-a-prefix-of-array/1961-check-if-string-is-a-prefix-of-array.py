class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        p=""
        for i in words:
            p+=i
            if p==s:
                return True
            if len(p)>len(s):
                return False
        return False

        

        