class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        first_largest,second_largest,third_largest=float("-inf"),float("-inf"),float("-inf")
        first_smallest,second_smallest=float("inf"),float("inf")
        for i in range(0,len(nums)):
            if nums[i]>first_largest:
                third_largest=second_largest
                second_largest=first_largest
                first_largest =nums[i]      
            elif nums[i]>second_largest:
                third_largest=second_largest
                second_largest=nums[i]
            elif nums[i]>third_largest:
                third_largest=nums[i]

            if nums[i]<first_smallest:
                second_smallest=first_smallest
                first_smallest=nums[i]
            elif nums[i]<second_smallest:
                second_smallest=nums[i]
        b=first_largest*second_largest*third_largest
        c=first_largest*first_smallest*second_smallest
        m=max(b,c)
        return m


                

        