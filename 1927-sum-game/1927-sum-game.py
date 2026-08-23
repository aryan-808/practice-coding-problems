class Solution:
    def sumGame(self, num: str) -> bool:
        left_sum,right_sum=0,0
        left_q,right_q=0,0
        for i in range(0,len(num)//2):
            if num[i]=="?":
                left_q+=1
            else:
                left_sum+=int(num[i])
        for j in range(len(num)//2,len(num)):
            if num[j]=="?":
                right_q+=1
            else:
                right_sum+=int(num[j])

        t= left_q+right_q
        if t%2 !=0:
            return True
        if left_sum+ 4.5*(left_q) ==right_sum+4.5*(right_q):
            return False
        else:
            return True        

        
        