# Definition for singly-linked list.
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

        
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        stack = []
        curr = head
        start = ListNode(-1,head)
        wait = start

        while curr:

            stack.append(curr)
            next_node = curr.next
            
            if len(stack) == k:
                wait.next = stack[-1] 
                node = None   
                while len(stack) > 0:
                    node = stack.pop()
                    if len(stack) > 0:
                        node.next = stack[-1]
                    else:
                        wait = node
                        wait.next = None 


            curr = next_node   
        
        last = None
        
        while len(stack) > 0:
            last = stack.pop()

        wait.next = last    

            
        return start.next


head = [3]
k = 1

curr = start = ListNode(-1,None)

for num in head:
    curr.next = ListNode(num)
    curr = curr.next

sol = Solution()
res = sol.reverseKGroup(start.next, k)