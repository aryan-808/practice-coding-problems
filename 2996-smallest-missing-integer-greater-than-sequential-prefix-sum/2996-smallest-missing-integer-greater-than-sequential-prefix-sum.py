class Solution:
    def missingInteger(self, nums: List[int]) -> int:
        m=set(nums)
        s=nums[0]
        for j in range(1,len(nums)):
            if nums[j] == nums[j - 1] + 1:
                s+=nums[j]
            else:
                break
        while s>0:
            if s in m:
                s+=1
            else:
                return s

            

        


        


        