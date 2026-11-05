from functools import cache

class Solution:
    def calculateMinimumHP(self, grid):
        m = len(grid)
        n = len(grid[0])

        @cache
        def solve(health, i, j):
            if i >= m or j >= n:
                return False

            health += grid[i][j]

            if health <= 0:
                return False

            if i == m - 1 and j == n - 1:
                return True

            return solve(health, i + 1, j) or solve(health, i, j + 1)

        l = 1
        r = 200 * 200 * 1000

        while l < r:
            mid = (l + r) // 2

            if solve(mid, 0, 0):
                r = mid
            else:
                l = mid + 1

        return l