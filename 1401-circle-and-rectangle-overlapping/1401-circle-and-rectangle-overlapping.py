class Solution:
    def checkOverlap(self, radius: int, xCenter: int, yCenter: int, x1: int, y1: int, x2: int, y2: int) -> bool:
        i=max(x1,min(xCenter,x2))
        j=max(y1,min(yCenter,y2))
        a=(i-xCenter)**2+(j-yCenter)**2
        if a<= radius**2:
            return True
            
        return False

        