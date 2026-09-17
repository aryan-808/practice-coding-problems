class Solution:
    def minSumOfLengths(self, arr: list[int], target: int) -> int:
        n=len(arr)
        best=[float("inf")]*n
        left=0
        s=0
        ans=float("inf")
        for i in range(0,n):
            s+=arr[i]
            while s>target:
                s-=arr[left]
                left+=1
            
            if i>0:
                best[i]=best[i-1]
            if s==target:
                curr=i-left+1
                if left>0 and best[left-1]!=float("inf"):
                    ans=min(ans,curr+best[left-1])
                best[i]=min(best[i],curr)
        if ans==float("inf"):
            return -1

        return ans
