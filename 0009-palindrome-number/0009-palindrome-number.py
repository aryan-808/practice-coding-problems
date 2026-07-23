class Solution:
    def isPalindrome(self, x) -> bool:
        s=str(x)
        a=[]
        for i in s:
            a.append(i)
        a.reverse()
        if s=="".join(a):
            return True
        else:
            return False 
        
    


        
        