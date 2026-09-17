class Solution:
    def findKthLargest(self, nums, k):
        # target = len(nums) - k

        # def partition(left, right, pivot_index):
        #     pivot = nums[pivot_index]

        #     # Move pivot to the end
        #     nums[pivot_index], nums[right] = nums[right], nums[pivot_index]

        #     store = left
        #     for i in range(left, right):
        #         if nums[i] < pivot:
        #             nums[store], nums[i] = nums[i], nums[store]
        #             store += 1

        #     # Move pivot to its final place
        #     nums[store], nums[right] = nums[right], nums[store]
        #     return store

        # left, right = 0, len(nums) - 1

        # while True:
        #     pivot_index = random.randint(left, right)
        #     pivot_index = partition(left, right, pivot_index)

        #     if pivot_index == target:
        #         return nums[pivot_index]
        #     elif pivot_index < target:
        #         left = pivot_index + 1
        #     else:
        #         right = pivot_index - 1
        


        arr=[]
        n=len(nums)
        for i in range(k):
            heapq.heappush(arr,nums[i])
        for i in range(k,n):
            if nums[i]>arr[0]:
                heapq.heappop(arr)
                heapq.heappush(arr,nums[i])
        return arr[0]
        
    