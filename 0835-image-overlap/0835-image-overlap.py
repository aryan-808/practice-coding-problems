class Solution:
    def largestOverlap(self, img1: List[List[int]], img2: List[List[int]]) -> int:
        i1,j1,i2,j2=[],[],[],[]
        for i in range(0,len(img1)):
            for j in range(0,len(img1[0])):
                if img1[i][j]==1:
                    i1.append(i)
                    j1.append(j)
        for i in range(0,len(img2)):
            for j in range(0,len(img2[0])):
                if img2[i][j]==1:
                    i2.append(i)
                    j2.append(j)
        f={}
        for x in range(len(i1)):
            for y in range(len(i2)):
                a=i1[x]-i2[y]
                b=j1[x]-j2[y]
                shift=(a,b)
                f[shift]=f.get(shift,0)+1
        return (max(f.values(),default=0))
        