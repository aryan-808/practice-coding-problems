class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        first=-1
        rec=-1
        midi=float("inf")
        pos=1
        prev=head
        temp=prev.next
        nxt=temp.next
        while nxt:
            if prev.val > temp.val < nxt.val or prev.val <temp.val > nxt.val:
                if first==-1:
                    first=pos
                else:
                    midi=min(midi,pos-rec)
                rec=pos
            pos+=1
            prev=temp
            temp=nxt
            nxt=nxt.next
        if first==-1 or first==rec:
            return [-1,-1]
        maxi=0
        maxi=max(maxi,rec-first)
        return [midi,maxi]
