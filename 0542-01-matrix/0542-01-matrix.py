from collections import deque
class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        m = len(mat)
        n = len(mat[0])
        visit= [[0] * n for _ in range(m)]

        dirs = [[0] * n for _ in range(m)]
        queue=deque()
        for i in range(0,m):
            for j in range(0,n):
                if mat[i][j]==0:
                    queue.append([i,j,0])
                    visit[i][j]=1
        while queue:
            a,b,d=queue.popleft()
            dirs[a][b]=d
            for x,y in [(-1,0),(1,0),(0,-1),(0,1)]:
                ni,nj=a+x,b+y
                if ni<0 or ni>=m or nj<0 or nj>=n:
                    continue

                if visit[ni][nj]==1:
                    continue
                queue.append([ni,nj,d+1])
                visit[ni][nj]=1
        return dirs
