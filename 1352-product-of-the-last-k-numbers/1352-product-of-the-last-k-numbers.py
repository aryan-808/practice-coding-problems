class ProductOfNumbers:
    def __init__(self):
        self.stack=[1]
    def add(self, num: int) -> None:
        if num==0:
            self.stack=[1]
        else:
            self.stack.append(self.stack[-1]*num)
    def getProduct(self, k: int) -> int:
        n=len(self.stack)
        if k>=n:
            return 0
        x=self.stack[-1]
        y=self.stack[-1-k]
        return x//y
