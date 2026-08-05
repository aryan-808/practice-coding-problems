class Solution:
    def checkStrings(self, s1: str, s2: str) -> bool:
        e1,e2={},{}
        o1,o2={},{}
        for i in range(len(s1)):
            if i%2==0:
                e1[s1[i]]=e1.get(s1[i],0)+1
                e2[s2[i]]=e2.get(s2[i],0)+1
            else:
                o1[s1[i]]=o1.get(s1[i],0)+1
                o2[s2[i]]=o2.get(s2[i],0)+1
        if e1==e2 and o1==o2:

            return True 
        else:
            return False       