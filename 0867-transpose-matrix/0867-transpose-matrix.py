class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        r=len(matrix)
        c=len(matrix[0])
        res=[[0]*r for _ in range(c)]
        for i in range(0,r):
            for j in range(0,c):
                res[j][i]=matrix[i][j] 
        return res       