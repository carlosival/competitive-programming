
from typing import List, Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        prev_count = count = 0
        prev =  start = ListNode(-1, head)
        curr = head

        while curr != None:
            
            if count - prev_count == n:
                prev = prev.next
                prev_count +=1 

            
            curr = curr.next          
            count+=1
        
        prev.next = prev.next.next

        return start.next