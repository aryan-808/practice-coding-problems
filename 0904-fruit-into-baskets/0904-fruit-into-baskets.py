class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        has={}
        l,r,ans=0,0,0
        while r<len(fruits):
            has[fruits[r]]=has.get(fruits[r],0)+1
            if len(has)>2:
                
                has[fruits[l]]-=1
                if has[fruits[l]]==0:
                    del has[fruits[l]]
                l+=1
            if len(has)<=2:
                ans=max(ans,r-l+1)
            r+=1

        return ans
