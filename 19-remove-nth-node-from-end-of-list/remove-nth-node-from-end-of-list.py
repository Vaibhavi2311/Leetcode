# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        '''length=0
        temp=head
        while temp is not None:
            length+=1
            temp=temp.next
        if length==n:
            newhead=head.next
            return newhead
        ps=length-n
        temp=head
        count=1
        while count<ps:
            temp=temp.next
            count+=1
        temp.next=temp.next.next
        return head'''
        slow=head
        fast=head
        for _ in range(n):
            fast=fast.next
        if fast==None:
            return head.next
        while fast.next is not None:
            slow=slow.next
            fast=fast.next
        slow.next=slow.next.next
        return head