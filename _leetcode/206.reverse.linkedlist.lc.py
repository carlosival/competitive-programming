from typing import Optional

# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:

    def reverseListHelper(self, head: Optional[ListNode], start) -> ListNode:
        
        if not head: 
            return start

        prev = self.reverseListHelper(head.next, start)

        head.next = None
        prev.next = head    
        
        return head

    def reverseLinkedList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = ListNode()
        
        self.reverseListHelper(head, dummy)  

        return dummy.next 