class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        mini=float("inf")
        for i in range(len(nums)):
            for j in range(i+l,min(len(nums),i+r)+1):
                x=sum(nums[i:j])
                if x>0:
                    mini=min(mini,x)
        return mini if mini!=float("inf") else -1

                    
            


        