# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        if not lists:
            return None
        def solve(l1,l2):
            if l1==None:
                return l2
            if l2==None:
                return l1
            if l1.val < l2.val:
                l1.next=solve(l1.next,l2)
                return l1
            else:
                l2.next=solve(l1,l2.next)
                return l2
        def partition(s,e,lists):
            if s==e:
                return lists[s]
            m=s+((e-s)//2)
            L1=partition(s,m,lists)
            L2=partition(m+1,e,lists)
            return solve(L1,L2)
        return partition(0,len(lists)-1,lists)
