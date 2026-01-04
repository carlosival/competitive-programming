from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        dummy_res = ListNode()
        curr = dummy_res
        start = dummy_res
        curr_list1 = list1
        curr_list2 = list2

        while curr_list1 or curr_list2:

            if (curr_list1 and curr_list2 and curr_list2.val < curr_list1.val) or not curr_list1:
                curr.next = curr_list2
                curr_list2 = curr_list2.next
            else:
                curr.next = curr_list1
                curr_list1 = curr_list1.next   
            
            curr = curr.next 
            
        return start.next
    

list1 = [1,2,4]
list2 = [1,3,4]

l1 = ListNode()
curr1 = l1
l2 = ListNode()
curr2 = l2

for n in list1:
    curr1.next = ListNode(n)
    curr1 = curr1.next

for n in list2:
    curr2.next = ListNode(n)
    curr2 = curr2.next


sol = Solution()
res = sol.mergeTwoLists(l1.next, l2.next)