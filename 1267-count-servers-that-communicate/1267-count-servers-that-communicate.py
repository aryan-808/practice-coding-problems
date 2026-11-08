class Solution:
    def countServers(self, grid: list[list[int]]) -> int:
        c=0
        m=len(grid)
        n=len(grid[0])
        def solve(i,j,grid):
            nonlocal c
            if i<0 or i>=m or j<0 or j>=n:
                return False
            if grid[i][j]==0:
                return False
            count=0
            for a in range(m):
                if grid[a][j]==1:
                    count+=1
            for b in range(n):
                if grid[i][b]==1:
                    count+=1
            if count>2:
                c+=1
                return True
            return False
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1:
                    solve(i,j,grid)

        return c


            
            
            

        