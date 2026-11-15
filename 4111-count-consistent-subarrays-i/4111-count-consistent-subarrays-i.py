class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        x=0
        c=0
        for i in range(len(nums)):
            for j in range(i+1,len(nums)+1):
                x=min(nums[i:j])
                q=nums[i]
                for a in range(i+1,j):
                    q=q & nums[a]
                if x==q:
                    c+=1
        return c


        

        