class ProductOfNumbers:
    def __init__(self):
        self.stack=[]
    def add(self, num: int) -> None:
        if num==0:
            self.stack=[]
        else:
            self.stack.append(num)
    def getProduct(self, k: int) -> int:
        n=len(self.stack)
        if k>n:
            return 0
        x=math.prod(self.stack)
        z=self.stack[:n-k]
        y=math.prod(z)
        return x//y
