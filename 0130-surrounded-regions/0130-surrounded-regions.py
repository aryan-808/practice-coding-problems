class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        #1=dfs 
        #2=bfs
        """
        # m=len(board)
        # n=len(board[0])
        # visit=[[0]*n for _ in range(m)] 
        # def dfs(i,j,m,n,visit,board):
            
        #     if i<0 or j<0 or i>=m or j>=n:
        #         return
        #     if board[i][j]=="X" or visit[i][j]==1:
        #         return
        #     visit[i][j]=1
        #     dfs(i-1,j,m,n,visit,board)
        #     dfs(i+1,j,m,n,visit,board)
        #     dfs(i,j-1,m,n,visit,board)
        #     dfs(i,j+1,m,n,visit,board)
        # for i in range(m):
        #     for j in range(n):
        #         if i==0 or j==0 or j==n-1 or i==m-1:
        #             if board[i][j]=="O":
        #                 dfs(i,j,m,n,visit,board)
        # for i in range(m):
        #     for j in range(n):
        #         if board[i][j]=="O" and visit[i][j]==0:
        #             board[i][j]="X"
        # return 
        m=len(board)
        n=len(board[0])
        visit=[[0]*n for _ in range(m)] 
        queue=deque()
        for i in range(m):
            for j in range(n):
                if i==0 or j==0 or i==m-1 or j==n-1:
                    if board[i][j]=="O":
                        queue.append([i,j])
                        visit[i][j]=1
        while queue:
            a,b =queue.popleft()
            for x,y in [(1,0),(-1,0),(0,1),(0,-1)]:
                ni=a+x
                nj=y+b
                if ni<0 or ni>=m or nj<0 or nj>=n:
                    continue
                if board[ni][nj]=="O" and visit[ni][nj]==0:
                    queue.append([ni,nj])
                    visit[ni][nj]=1
        for i in range(m):
            for j in range(n):
                if board[i][j]=="O" and visit[i][j]==0:
                    board[i][j]="X"
        return 


        





