class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(s)
        if m == 0:
            return True
        if m > len(t):
            return False
        i = 0  
        j = 0  
        for x in t:
            if i < m and s[i] == x:
                i += 1
            i = max(i, j + 1)
            if j < m and s[j] == x:
                j += 1
            if i >= m or j >= m:
                return True
        return False
