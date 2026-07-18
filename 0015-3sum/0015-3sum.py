class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        ans=set()
        for i in range(0,len(nums)):
            my=set()
            for j in range(i+1,len(nums)):
                t=-(nums[i]+nums[j])
                if t in my:
                    temp=[nums[i],nums[j],t]
                    temp.sort()
                    ans.add(tuple(temp))
                my.add(nums[j])
        return [list(res)for res in ans]


                        

        