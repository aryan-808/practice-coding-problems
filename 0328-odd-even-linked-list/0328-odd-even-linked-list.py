class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return head
        t = head
        o = []
        while t is not None:
            o.append(t.val)
            if t.next:
                t = t.next.next
            else:
                break
        u = head.next
        while u is not None:
            o.append(u.val)
            if u.next:
                u = u.next.next
            else:
                break
        t = head
        i = 0
        while t is not None:
            t.val = o[i]
            t = t.next
            i += 1
        return head