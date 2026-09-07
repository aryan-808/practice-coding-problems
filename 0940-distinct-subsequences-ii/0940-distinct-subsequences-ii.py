class Solution:
    def distinctSubseqII(self, s: str) -> int:
        MOD = 10**9 + 7
        t = 1       
        l = {}
        for ch in s:
            new= (2 * t - l.get(ch, 0)) % MOD
            l[ch] = t
            t = new
        return (t - 1) % MOD
        