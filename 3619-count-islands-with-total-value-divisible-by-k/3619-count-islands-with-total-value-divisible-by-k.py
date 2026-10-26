class Solution:
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        m=len(grid)
        n=len(grid[0])
        count=0
        def dfs(i,j):
            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] == 0:
                return 0
            curr=grid[i][j]
            grid[i][j]=0
            s=curr
            s+=dfs(i,j+1)
            s+=dfs(i,j-1)
            s+=dfs(i-1,j)
            s+=dfs(i+1,j) 
            return s
        for i in range(0,m):
            for j in range(0,n):
                if grid[i][j]>0:
                    x=dfs(i,j)
                    if x%k==0:
                        count+=1
        return count



        
        