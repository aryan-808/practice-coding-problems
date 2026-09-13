class Solution:
    def largestOverlap(self, img1: List[List[int]], img2: List[List[int]]) -> int:
        i1,i2,j1,j2=[],[],[],[]
        for i in range(len(img1)):
            for j in range(len(img1[0])):
                if img1[i][j]==1:
                    i1.append(i)
                    j1.append(j)
        for i in range(len(img2)):
            for j in range(len(img2[0])):
                if img2[i][j]==1:
                    i2.append(i)
                    j2.append(j)
        has={}
        for i in range(len(i1)):
            for j in range(len(i2)):
                a=i2[j]-i1[i]
                b=j2[j]-j1[i]
                shift=(a,b)
                has[shift]=has.get(shift,0)+1
        return max(has.values(),default=0)