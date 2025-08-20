# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next
class Solution:

    def helper_swap(self,head, node1,node2, tail):

        if not head or not node1 or not node2:
            return

        head.next = node2
        node2.next = node1
        node1.next = tail

        if not tail or not tail.next:
            return 

        self.helper_swap(node1,tail,tail.next,tail.next.next)           

    
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if not head or not head.next:
            return head

        dummy = ListNode(0,head)