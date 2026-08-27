class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n=len(nums)
        x=-1
        for i in range(n-1,0,-1):
            if nums[i]>nums[i-1]:
                
                x=i-1
                break
        if x== -1:
            nums.reverse()
            return 
        for j in range(n-1,x,-1):
            if nums[j]>nums[x]:
                nums[j],nums[x]=nums[x],nums[j]
                break
        l=x+1
        r=n-1
        while l<r:
            nums[l],nums[r]=nums[r],nums[l]
            l+=1
            r-=1






            
        

        