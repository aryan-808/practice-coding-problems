class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]
        brac=[""]*(n*2)

        def solve(i,subset, total,res,brac,n):
            if i>=len(brac):
                if total==0:
                    res.append("".join(subset[:]))

                return 
            if total>len(brac)//2:
                return
            if total<0:
                return
            
            subset.append("(")
            s=total+1
            solve(i+1,subset,s,res,brac,n)
            
            subset.pop()
            subset.append(")")
            s=total-1
            solve(i+1,subset,s,res,brac,n)
            subset.pop()
        solve(0,[],0,res,brac,n)
        return res





        
        