class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        
        for i in range(0,len(nums)):
            b=0
            if nums[i]<10:
                if nums[i]==i:
                    return i
            else:
                q=nums[i]
                while q:
                    a=q%10
                    b+=a
                    q=q//10
                if b==i:
                    return i
                    
        return -1