# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        t=head
        c=0
        while t!=None :
            c+=1
            t=t.next
        if c==n:
            head=head.next
            return head
        pos=c-n
        i=1
        t=head
        while i!=pos:
            t=t.next
            i+=1
        t.next=t.next.next
        return head

        