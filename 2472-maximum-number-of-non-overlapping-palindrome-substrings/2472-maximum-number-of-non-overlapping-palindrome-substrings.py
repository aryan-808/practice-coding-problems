class Solution:
    def maxPalindromes(self, s: str, k: int) -> int:
        n = len(s)
        i = 0
        c = 0
        maxi = 0  
        for j in range(0, n): 
            start = j - k + 1
            if start >= i:
                a = s[start : j + 1]
                b = s[j : start - 1 : -1] if start > 0 else s[j::-1]
                if a == b:
                    c += 1
                    i = j + 1 
                    maxi = max(maxi, c)
                    continue 
            start_k1 = j - (k + 1) + 1
            if start_k1 >= i:
                a = s[start_k1 : j + 1]
                b = s[j : start_k1 - 1 : -1] if start_k1 > 0 else s[j::-1]
                if a == b:
                    c += 1
                    i = j + 1 
            maxi = max(maxi, c)
        return maxi
