# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        '''arr=[]
        temp=head

        while temp:
            arr.append(temp.val)
            temp=temp.next

        arr.sort()

        temp=head
        i=0
        while temp:
            temp.val=arr[i]
            i+=1
            temp=temp.next
        return head'''
        if head is None or head.next is None:
            return head

        slow=head
        fast=head
        prev=None

        while fast and fast.next:
            prev=slow
            slow=slow.next
            fast=fast.next.next

        prev.next=None

        left=self.sortList(head)
        right=self.sortList(slow)

        return self.merge(left,right)

    def merge(self,l1,l2):
        dummy=ListNode(0)
        temp=dummy

        while l1 and l2:
            if l1.val<l2.val:
                temp.next=l1
                l1=l1.next
            else:
                temp.next=l2
                l2=l2.next
            temp=temp.next
        if l1:
            temp.next=l1
        if l2:
            temp.next=l2
        return dummy.next