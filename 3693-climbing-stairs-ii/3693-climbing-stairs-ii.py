class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        # @cache
        # def solve(i):
        #     if i == n:
        #         return 0
        #     x = float('inf')
        #     j = i + 1
        #     if j <= n:
        #         x = costs[j-1] + ((j-i)*(j-i)) + solve(j)
        #     j = i + 2
        #     if j <= n:
        #         x = min(x, costs[j-1] + ((j-i)*(j-i)) + solve(j))
        #     j = i + 3
        #     if j <= n:
        #         x = min(x, costs[j-1] + ((j-i)*(j-i)) + solve(j))
        #     return x
        # return solve(0)
        a=b=c=0
        for i in range(n):
            a,b,c=b,c,min(a+9,b+4,c+1)+costs[i]
        return c