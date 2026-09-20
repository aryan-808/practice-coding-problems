class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        if image[sr][sc]==color:
            return image
        m=len(image)
        n=len(image[0])
        q=image[sr][sc]
        queue=deque()
        queue.append((sr,sc))
        while queue:
            
            x,y=queue.popleft()
            image[x][y]=color
            if x<m-1 and image[x+1][y]==q:
                image[x+1][y]=color
                queue.append((x+1,y))
            if x>0 and image[x-1][y]==q:
                image[x-1][y]=color
                queue.append((x-1,y))
            if y<n-1 and image[x][y+1]==q:
                image[x][y+1]=color
                queue.append((x,y+1))
            if y>0 and image[x][y-1]==q:
                image[x][y-1]=color
                queue.append((x,y-1))
        return image


            
        



        
        