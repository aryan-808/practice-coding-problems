class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        n=len(cardPoints)
        t=0
        i,j=0,n-1
        while i<k:
            t+=cardPoints[i]
            i+=1
        ans=t
        i-=1
        while i>=0:
            t=t+cardPoints[j]-cardPoints[i]
            ans=max(t,ans)
            i-=1
            j-=1
        return ans