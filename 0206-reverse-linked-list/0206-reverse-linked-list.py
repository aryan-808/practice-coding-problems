class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        t=head
        
        x=[]
        while t!=None :
            x.append(t.val)
            t=t.next
        t=head
        while t!=None:
            e=x.pop()
            t.val=e
            t=t.next
        return head





        