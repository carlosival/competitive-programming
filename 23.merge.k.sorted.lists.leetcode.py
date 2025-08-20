import math
from typing import List, Optional
from queue import PriorityQueue

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

            if len(lists) == 0:
                return None

            last = ListNode() # Dummy First
            start = last
            n = len(lists)
            pq = PriorityQueue()

            #Prepared Priority Queue    
            for i in range(n):
                if lists[i] != None:
                    pq.put((lists[i].val, i))

            while not pq.empty():

                val, i  = pq.get()

                new_node = ListNode(val)
                last.next = new_node
                last = new_node

                lists[i] = lists[i].next     
                
                if lists[i] != None:
                    pq.put((lists[i].val, i))

            return start.next
    

lists = [[]] #[[1,4,5],[1,3,4],[2,6]]
in_linked_list = []    

for list in lists:
    start = ListNode(list[0])
    last = start
    for i in range(1,len(list)):
        new = ListNode(list[i])
        last.next = new
        last = new
    in_linked_list.append(start)

sol = Solution()
res = sol.mergeKLists(in_linked_list)   