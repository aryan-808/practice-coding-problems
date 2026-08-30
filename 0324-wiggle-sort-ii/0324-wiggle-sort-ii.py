class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.

        """
        n=len(nums)
        x=(n-1)//2
        i=x
        j=n-1
        arr=sorted(nums)
        
        for a in range(0,n,2):
            nums[a]=arr[i]
            i-=1
        for b in range(1,n,2):
            nums[b]=arr[j]
            j-=1
        return

            

        