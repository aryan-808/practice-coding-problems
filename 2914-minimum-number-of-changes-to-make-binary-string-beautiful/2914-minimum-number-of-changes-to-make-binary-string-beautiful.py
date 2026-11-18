class Solution:
    def minChanges(self, s: str) -> int:
        def solve(s):
            x, y, m = 0, 0, 0
            for i in range(len(s)):
                if s[i] == "0":
                    x += 1
                else:
                    y += 1
            m = max(m, x, y)
            if m == x:
                return "zero"
            else:
                return "one"
        n = len(s) // 2
        if len(s) == 2:             
            return 1 if s[0] != s[1] else 0
        if n % 2 != 0:                
            n += 1
        a = s[:n]
        b = s[n:]
        p, q = 0, 0
        if len(a) > 2:               
            p = self.minChanges(a)
        elif solve(a) == "zero":
            for i in range(len(a)):
                if a[i] == "1":
                    p += 1
        else:
            for i in range(len(a)):
                if a[i] == "0":
                    p += 1
        if len(b) > 2:             
            q = self.minChanges(b)
        elif solve(b) == "zero":
            for i in range(len(b)):
                if b[i] == "1":
                    q += 1
        else:
            for i in range(len(b)):
                if b[i] == "0":
                    q += 1

        return p + q
