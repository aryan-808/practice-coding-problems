class Solution:
    def isPalindrome(self, x) -> bool:
        s=str(x)
        e=s[::-1]
        # a=[]
        # for i in s:
        #     a.append(i)
        # a.reverse()

        if s==e:
            return True
        else:
            return False 
        
    


        
        