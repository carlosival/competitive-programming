
from typing import List, Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:

    
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:

        count = 0
        curr = start = head
        prev = None
        
        while curr != None:
            count+=1  
            
            if count == left:
                
                prev_rev = curr
                start_rev = curr
                curr_rev = curr.next
                count+=1
                
                while curr_rev != None and count <= right:
                    count+=1   
                     
                    next_node = curr_rev.next
                    curr_rev.next = prev_rev
                    prev_rev = curr_rev
                    curr_rev = next_node
                
                if prev:
                    prev.next = prev_rev
                else:
                    start =  prev_rev   
                   
                start_rev.next = curr_rev

                curr = None

            else:    
                prev = curr
                curr = curr.next    

            
        return start

head = [1,2] 
left = 1 
right = 2
list = curr = ListNode()

for num in head:
    curr.next = ListNode(num)
    curr = curr.next

sol = Solution()
res = sol.reverseBetween(list.next, left, right)