class Solution:
    def maxIceCream(self, costs: list[int], coins: int) -> int:
        c=0
        d=0
        costs=sorted(costs)
        if sum(costs)<coins:
            return len(costs)
        if costs[0]>coins:
            return 0
        for i in range(len(costs)):
            if c+costs[i]<=coins:
                c+= costs[i]
                d+=1
            else:
                break
        return d



            
        