class Solution:
    def bitwiseComplement(self, n: int) -> int:
        if n==0:
            return 1
        temp=n
        bits=0
        while temp:
            bits+=1
            temp>>=1
        mask=(1<<bits)-1
        ans=n^mask
        return ans
        