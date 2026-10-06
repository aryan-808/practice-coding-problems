class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:
        m=len(arr1)
        n=len(arr2)
        my_set=set()
        m,x=0,0
        for i in arr1:
            while i:
                my_set.add(i)
                i=i//10
        for j in arr2:
            while j:
                if j in my_set:
                    x=len(str(j))
                    m=max(m,x)
                    break
                j=j//10
        return m

        # x,y=0,0
        # maxi=0
        # for i in range(m):
        #     for j in range(n):
        #         x=str(arr1[i])
        #         y=str(arr2[j])
        #         d=0
        #         for a in range(min(len(x),len(y))):
        #             if x[a]==y[a]:
        #                 d+=1
        #             else:
        #                 break
        #         maxi=max(maxi,d)
        # return maxi
        