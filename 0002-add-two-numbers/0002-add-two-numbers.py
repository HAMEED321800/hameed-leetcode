# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        first  = l1;second = l2
        first_list = [];second_list = []
        while first and second:
            first_list.append(str(first.val))
            first = first.next
            second_list.append(str(second.val))
            second = second.next
        while first:
            first_list.append(str(first.val))
            first = first.next
        while second:
            second_list.append(str(second.val))
            second = second.next
        first_list = ''.join(first_list)[::-1] 
        second_list = ''.join(second_list)[::-1]
        result = str(int(first_list)+int(second_list))
        result = result[::-1]
        head = ListNode()
        start = head
        for i in result:
            start.next = ListNode(int(i))
            start = start.next
        return head.next