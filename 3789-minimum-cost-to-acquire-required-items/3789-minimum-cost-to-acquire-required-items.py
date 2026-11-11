class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        a=max(need2,need1)
        b=min(need2,need1)
        if b==need2:
            q=cost1
        else:
            q=cost2
        x=a*costBoth
        y=(need1*cost1)+(need2*cost2)
        z=(b*costBoth)+((a-b)*q)
        return min(x,y,z)
        


        