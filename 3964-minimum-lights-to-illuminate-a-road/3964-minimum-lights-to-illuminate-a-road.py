class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        res = [0] * (n+1)
        c = 0        
        for i in range(n):
            v = lights[i]
            if v ==0:
                continue
            res[max(0, i - v)] += 1
            res[min(n, i + v + 1)] -= 1
        r=0
        a=0
        c=0
        for i in range(n):
            a+=res[i]
            if a>0 or i<c:
                continue
            r+=1
            c=i+3
        return r