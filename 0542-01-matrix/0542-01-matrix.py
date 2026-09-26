class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        m=len(mat)
        n=len(mat[0])
        visit=[[0]*n for _ in range(m)]
        dist=[[0]*n for _ in range(m)]
        queue=deque()
        for i in range(m):
            for j in range(n):
                if mat[i][j]==0:
                    queue.append([i,j,0])
                    visit[i][j]=1
        while queue:
            a,b,d =queue.popleft()
            dist[a][b]=d
            for x,y in [(-1,0),(1,0),(0,1),(0,-1)]:
                p=a+x
                q=b+y
                if p<0 or p>=m or q<0 or q>=n:
                    continue
                if visit[p][q]==1:
                    continue
                queue.append([p,q,d+1])
                visit[p][q]=1
        return dist