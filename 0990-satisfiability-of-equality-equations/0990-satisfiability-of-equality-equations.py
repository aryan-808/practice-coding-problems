class Solution:
    def equationsPossible(self, equations: list[str]) -> bool:
        parent=[i for i in range(26)]
        rank=[0]*26
        def find(x):
            if x==parent[x]:
                return x
            parent[x]=find(parent[x])
            return parent [x]
        def union(pu,pv):
            if pu==pv:
                return
            if rank[pu]<rank[pv]:
                parent[pu]=pv
            elif rank[pu]>rank[pv]:
                parent[pv]=pu
            else:
                parent[pv]=pu
                rank[pu]+=1
        for i in equations:
            if i[1]== "=":
                u = ord(i[0]) - ord('a')
                v = ord(i[-1]) - ord('a')
                union(find(u), find(v))
        for i in equations:
            if i[1]=="!":
                a=ord(i[0])-ord("a")
                b=ord(i[-1])-ord("a")
                x=find(a)
                y=find(b)
                if x==y:
                    return False
        return True

         