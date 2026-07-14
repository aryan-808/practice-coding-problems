class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        rows = len(board)
        cols = len(board[0])
        c = [row[:] for row in board]
        for i in range(rows):
            for j in range(cols):
                count = 0
                if i > 0 and c[i-1][j] == 1:
                    count +=1
                if i < rows-1 and c[i+1][j] == 1:
                    count += 1
                if j > 0 and c[i][j-1] == 1:
                    count+= 1
                if j < cols-1 and c[i][j+1] == 1:
                    count += 1
                if i > 0 and j > 0 and c[i-1][j-1] == 1:
                    count += 1
                if i > 0 and j < cols-1 and c[i-1][j+1] == 1:
                    count += 1
                if i < rows-1 and j > 0 and c[i+1][j-1] == 1:
                    count += 1
                if i < rows-1 and j < cols-1 and c[i+1][j+1] == 1:
                    count += 1
                if c[i][j] == 1:
                    if count==2 or count==3:
                        board[i][j] = 1
                    else:
                        board[i][j] = 0
                else:
                    if count == 3:
                        board[i][j] = 1
                    else:
                        board[i][j] = 0