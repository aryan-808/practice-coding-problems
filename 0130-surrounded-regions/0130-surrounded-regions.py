class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        if not board or not board[0]:
            return
        
        m = len(board)
        n = len(board[0])
        visit = [[0] * n for _ in range(m)]
        
        def dfs(r, c):
            if r < 0 or c < 0 or r >= m or c >= n:
                return
            if board[r][c] == "X" or visit[r][c] == 1:
                return
            
            visit[r][c] = 1  # Fixed: use assignment
            
            dfs(r - 1, c)
            dfs(r, c - 1)
            dfs(r + 1, c)
            dfs(r, c + 1)
            
        # Step 1: DFS from boundary 'O's
        for i in range(m):
            for j in range(n):
                if i == 0 or j == 0 or i == m - 1 or j == n - 1:
                    if board[i][j] == "O" and visit[i][j] == 0:
                        dfs(i, j)
                        
        # Step 2: Flip surrounded 'O's to 'X's
        for r in range(m):
            for c in range(n):
                # If it is 'O' and NOT visited from the border, it's surrounded
                if board[r][c] == "O" and visit[r][c] == 0:
                    board[r][c] = "X"  # Fixed: use assignment
        return