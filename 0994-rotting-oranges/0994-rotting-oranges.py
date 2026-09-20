class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        c = 0
        while True:
            changed = False
            frid = [row[:] for row in grid]
            for i in range(m):
                for j in range(n):
                    if grid[i][j] == 2:
                        if i > 0 and grid[i-1][j] == 1:
                            frid[i-1][j] = 2
                            changed = True
                        if i < m-1 and grid[i+1][j] == 1:
                            frid[i+1][j] = 2
                            changed = True
                        if j < n-1 and grid[i][j+1] == 1:
                            frid[i][j+1] = 2
                            changed = True
                        if j > 0 and grid[i][j-1] == 1:
                            frid[i][j-1] = 2
                            changed = True
            if changed!=True:
                break
            grid = frid
            c += 1
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    return -1
        return c