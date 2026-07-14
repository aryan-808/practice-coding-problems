class Solution:
    
    def gameOfLife(self, board: List[List[int]]) -> None:
        rows = len(board)
        cols = len(board[0])

        copy = [row[:] for row in board]

        for i in range(rows):
            for j in range(cols):
                live = 0

                # Top
                if i > 0 and copy[i-1][j] == 1:
                    live += 1

                # Bottom
                if i < rows-1 and copy[i+1][j] == 1:
                    live += 1

                # Left
                if j > 0 and copy[i][j-1] == 1:
                    live += 1

                # Right
                if j < cols-1 and copy[i][j+1] == 1:
                    live += 1

                # Top Left
                if i > 0 and j > 0 and copy[i-1][j-1] == 1:
                    live += 1

                # Top Right
                if i > 0 and j < cols-1 and copy[i-1][j+1] == 1:
                    live += 1

                # Bottom Left
                if i < rows-1 and j > 0 and copy[i+1][j-1] == 1:
                    live += 1

                # Bottom Right
                if i < rows-1 and j < cols-1 and copy[i+1][j+1] == 1:
                    live += 1

                # Apply rules
                if copy[i][j] == 1:
                    if live < 2 or live > 3:
                        board[i][j] = 0
                    else:
                        board[i][j] = 1
                else:
                    if live == 3:
                        board[i][j] = 1
                    else:
                        board[i][j] = 0

        