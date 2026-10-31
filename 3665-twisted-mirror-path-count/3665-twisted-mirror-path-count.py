class Solution:
    def uniquePaths(self, grid: List[List[int]]) -> int:
        x=(10**9)+7
        m=len(grid)
        n=len(grid[0])
        @cache
        def solve(i,j,di,dj):
            if i<0 or j<0 or i>=m or j>=n:
                return 0
            if i==m-1 and j==n-1:
                return 1
            if grid[i][j]==1:
                ni,nj,ndi,ndj=i,j,di,dj
                if di==1 and dj==0:
                    ni,nj=i,j+1
                    ndi,ndj=0,1
                elif di==0 and dj==1:
                    ni,nj=i+1,j
                    ndi,ndj=1,0
                return solve(ni,nj,ndi,ndj)%x
            else:
                r=solve(i,j+1,0,1)
                d=solve(i+1,j,1,0)
                return (r+d)%x
        t=solve(0,0,1,0)
        return t%x