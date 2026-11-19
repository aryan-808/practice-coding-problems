class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        # arr=[]
        # maxi=0
        # for i in range(len(position)):
        #     x=(target-position[i])//speed[i]
        #     arr.append(x)
        # arr.sort()
        # for i in range(len(arr)):
        #     if arr[]
        
        cars = sorted(zip(position, speed))
        times = [float(target - p) / s for p, s in cars]
        ans = 0
        while len(times) > 1:
            lead = times.pop()
            if lead < times[-1]: ans += 1 
            else: times[-1] = lead 
        return ans + bool(times) 
        