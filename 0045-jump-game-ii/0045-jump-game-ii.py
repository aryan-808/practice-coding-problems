class Solution:
    def jump(self, nums: List[int]) -> int:
        j,l,r=0,0,0
        
        while r<len(nums)-1:
            f=0
            for i in range(l,r+1):
                f=max(f,i+nums[i])
            
            l=r+1
            r=f
            j+=1
        return j
            
        