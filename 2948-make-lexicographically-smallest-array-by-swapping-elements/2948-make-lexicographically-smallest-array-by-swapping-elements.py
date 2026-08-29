class Solution:
    def lexicographicallySmallestArray(self, nums: List[int], limit: int) -> List[int]:
        n=len(nums)
        pair=[(nums[i],i)for i in range(n)]
        ans=[0]*n
        s=0
        pair.sort()
        for i in range(1,len(nums)+1):
            if i==n or pair[i][0]-pair[i-1][0]>limit:
                value,indice=[],[]
                for val,ind in pair[s:i]:
                    value.append(val)
                    indice.append(ind)
                indice.sort()
                for k in range(len(indice)):
                    ans[indice[k]]=value[k]
                s=i
        return ans