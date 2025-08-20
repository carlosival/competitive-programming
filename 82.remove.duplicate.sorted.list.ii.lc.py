# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

from typing import List, Optional

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:


        prev = start = ListNode( -10000, head)
        curr = head

        while curr != None:
            
            if curr.next and curr.val == curr.next.val:
                prev_equal = curr
                curr_equal = curr.next
                
                while curr_equal and prev_equal.val == curr_equal.val:
                    prev_equal = curr_equal
                    curr_equal = curr_equal.next

                prev.next = curr_equal
                curr = curr_equal
            
            else:
                prev = curr
                curr = curr.next

        
        return start.next          

                