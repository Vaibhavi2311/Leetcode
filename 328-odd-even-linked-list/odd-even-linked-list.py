# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head
        values=[]
        temp=head
        while temp:
            values.append(temp.val)
            if temp.next:
                temp=temp.next.next
            else:
                break
        temp=head.next
        while temp:
            values.append(temp.val)
            if temp.next:
                temp=temp.next.next
            else:
                break
        temp=head
        index=0
        while temp is not None:
            temp.val=values[index]
            index+=1
            temp=temp.next
        return head