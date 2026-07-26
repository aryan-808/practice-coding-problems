# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        c=0
        t=head
        while t!=None:
            t=t.next
            c+=1
        t=head
        for _ in range(0,c//2):
            t=t.next
        return t

        