# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        first=-1
        last=-1
        pos=0
        mini=float("inf")
        prev=head
        curr=prev.next
        nxt=curr.next
        while nxt:
            if prev.val>curr.val<nxt.val or prev.val<curr.val>nxt.val:
                if first==-1 :
                    first=pos
                else:
                    mini=min(mini,pos-last)
                last=pos

            pos+=1
            prev=curr
            curr=nxt
            nxt=nxt.next
        maxi=0
        if first==-1 or first==last:
            return[-1,-1]
        maxi=max(maxi,last-first)
        return [mini,maxi]
        