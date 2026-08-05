class Solution:
    def canBeEqual(self, s1: str, s2: str) -> bool:
        o1,e1=[],[]
        o2,e2=[],[]
        for i in range(0,4):
            if i%2==0:
                e1.append(s1[i])      
                e2.append(s2[i])
            else:
                o1.append(s1[i])
                o2.append(s2[i])
        if sorted(e1)==sorted(e2)and sorted(o1)==sorted(o2):
            return True
        else:
            return False
        