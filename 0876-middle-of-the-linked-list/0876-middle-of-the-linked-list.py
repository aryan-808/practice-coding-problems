class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        s=head
        f=head
        while f != None and f.next != None:
            s=s.next
            f=f.next.next
        return s

        