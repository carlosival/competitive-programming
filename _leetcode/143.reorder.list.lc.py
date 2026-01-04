from typing import Optional


# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next



class Solution:

    def findMid(self, start):
                 
        slow = fast = start
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        low_half = start 
        high_half = slow.next
        slow.next = None
        
        return  low_half, high_half   
        
    

    def reverseList(self, start): 
  
        curr = start
        prev = None
        
        while curr != None:

            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node


        return prev     



    def mergeList(self,list1,list2): 
        
        if list1 == None: return list2
        if list2 == None: return list1
        if list1 == None and list2 == None: return None
        
        start = list1    
        head1 = list1
        head2 = list2 
        
        
        while head1 != None and head2 != None:
            
            next_node1 = head1.next
            next_node2 = head2.next

            head1.next = head2 
            head2.next = next_node1    
             
            head1 = next_node1
            head2 = next_node2


        return start


    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """

        right, left = self.findMid(head)
        
        reverse_left = self.reverseList(left)

        return self.mergeList(right, reverse_left)


head = [1,2,3]

start = ListNode()
curr = start
for num in head:
    curr.next = ListNode(val=num)
    curr = curr.next

sol = Solution()
res = sol.reorderList(start.next)    