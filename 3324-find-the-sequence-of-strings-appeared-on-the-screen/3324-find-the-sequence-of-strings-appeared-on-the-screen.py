class Solution:
    def stringSequence(self, target: str) -> List[str]:
        if len(target)==0:
            return []
        arr=[]
        curr=""
        for i in target:
            curr+="a"
            arr.append(curr)
            for i in range(ord("b"),ord(i)+1):
                curr=curr[:-1]+ chr(i)
                arr.append(curr)
        return arr
