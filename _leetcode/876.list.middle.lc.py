from typing import List, Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:

        dummy = ListNode()
        dummy.next = head

        slow = dummy
        fast = dummy
        curr = dummy
        
        while fast:
            slow = slow.next
            fast = fast.next
            if fast: 
                fast = fast.next 

        return slow