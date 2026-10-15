class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        x=0
        a=0
        arr=[]
        for i in range(len(nums)):
            for j in range(i,len(nums)):
                x=len(set(nums[i:j+1]))
                arr.append(x)
        
        for i in range(len(arr)):
            a+=arr[i]**2
        return a

        