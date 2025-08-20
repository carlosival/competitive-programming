from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:

        prevPivot = None
        pivot = None
        prev = start = ListNode(-1,head)
        curr = head


        while curr:

            if not pivot and curr.val >= x:
                prevPivot = prev
                pivot = curr
                prev = curr
                curr = curr.next
            elif pivot and curr.val < x:
                next_node = curr.next
                prev.next = next_node

                prevPivot.next = curr
                curr.next = pivot

                prevPivot = curr
                curr = next_node
            else:
                prev = curr
                curr = curr.next

        return start.next     


head = [1,4,3,2,5,2]
x = 3

list = curr = ListNode()

for num in head:
    curr.next = ListNode(num)
    curr = curr.next

sol = Solution()
sol.partition(list.next,x)