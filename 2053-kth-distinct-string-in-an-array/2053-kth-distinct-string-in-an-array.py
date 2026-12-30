class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        has={}
        for i in range(len(arr)):
            has[arr[i]]=has.get(arr[i],0)+1
        for i in has:
            if has[i]==1:
                k-=1
                if k==0:
                    return i
        return "" 
        
        