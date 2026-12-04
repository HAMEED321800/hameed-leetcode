# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        stk = []
        curr = head
        
        while curr:
            stk.append(curr)
            curr = curr.next
        
        for i in range(n):
            x = stk.pop()
        
        if not stk:
            return head.next
        
        prev = stk[-1]
        prev.next = prev.next.next
        
    
        return head





        
        
        