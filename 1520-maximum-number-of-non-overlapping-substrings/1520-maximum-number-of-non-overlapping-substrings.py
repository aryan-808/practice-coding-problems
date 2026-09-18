class Solution:
    def maxNumOfSubstrings(self, s: str) -> list[str]:
        n=len(s)
        first,last={},{}
        for i in range(n):
            if s[i] not in first:
                first[s[i]]=i
            last[s[i]]=i
        interval=[]
        for i in range(n):
            if i!=first[s[i]]:
                continue
            start=i
            end=last[s[i]]
            j=start
            is_valid=True
            while j<=end:
                ch=s[j]
                if first[ch]<start:
                    is_valid=False
                    break
                end=max(end,last[ch])
                j+=1
            if is_valid:
                interval.append((start,end))
        interval.sort(key=lambda x:x[1])
        res=[]
        prev=-1
        for start,end in interval:
            if start>prev:
                res.append(s[start:end+1])
                prev=end
        return res
