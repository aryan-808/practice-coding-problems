class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        nums=set(nums)
        res=set()
        p=set()
        for a in nums:
            for b in nums:
                if a<=b:
                    y=a^b
                    p.add(y)
        res=set()
        for d in p:
            for c in nums:
    
                x=d^c
                res.add(x)
        return len(res)