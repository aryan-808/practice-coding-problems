class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m = len(grid)
        n = len(grid[0])

        k %= (m * n)  

        while k > 0:
            temp = grid[m - 1][n - 1]

            for i in range(m - 1, -1, -1):
                for j in range(n - 1, -1, -1):

                    if i == 0 and j == 0:
                        continue

                    elif j == 0:
                        grid[i][0] = grid[i - 1][n - 1]

                    else:
                        grid[i][j] = grid[i][j - 1]

            grid[0][0] = temp
            k -= 1

        return grid