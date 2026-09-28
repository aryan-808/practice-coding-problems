class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        has={}
        ans=[]
        for i in nums:
            has[i]=has.get(i,0)+1
        nums=sorted(has.keys())
        rounds=max(has.values())
        for i in range(1,rounds+1):
            for j in range(len(nums)):
                if has[nums[j]]>=i:
                    ans.append(nums[j])
        return ans






        