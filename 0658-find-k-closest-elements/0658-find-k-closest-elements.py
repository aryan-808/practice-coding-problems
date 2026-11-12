class Solution:
    def findClosestElements(self, nums, k, x):
        arr=[]
        for i in range(len(nums)):
            d=abs(nums[i]-x)
            arr.append((nums[i],d))
        arr.sort(key=lambda x:x[1])
        res=[]
        for i in range(k):
            res.append(arr[i][0])
        res.sort()
        return res