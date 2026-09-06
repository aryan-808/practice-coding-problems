class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        n, m = len(s), len(t)
        dp = [[-1] * (m + 1) for _ in range(n + 1)]
        def solve(s,t,i,j):
            if j==len(t):
                return 1
            if i==len(s):
                return 0
            if dp[i][j]!=-1:
                return dp[i][j]

            if s[i]==t[j]:
                dp[i][j]=solve(s,t,i+1,j+1)+solve(s,t,i+1,j)
            else:
                dp[i][j]= solve(s,t,i+1,j)
            return dp[i][j]
        return solve(s,t,0,0)
        