class Solution:         
    def setZeroes(self, matrix: List[List[int]]) -> None:
        r=len(matrix)
        c=len(matrix[0])
        ro=[0 for _ in range(0,r)]
        co=[0 for _ in range(0,c)]
        for i in range(0,r):
            for j in range(0,c):
                if matrix[i][j]==0:
                    ro[i]=1
                    co[j]=1
        for i in range(0,r):
            for j in range(0,c):
                if ro[i]==1 or co[j]==1:
                    matrix[i][j]=0
                    
