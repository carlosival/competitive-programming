from typing import Optional
import ctypes
import math
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random

class Solution:
    def copyRandomListExtraEspace(self, head: 'Optional[Node]') -> 'Optional[Node]':

        if head == None:
            return None

        old_new_map = {}

        curr = head

        while curr != None:
            old_new_map[curr] = Node(-1)
            curr = curr.next

        curr = head

        while curr != None :
            old_new_map[curr].val =  curr.val
            old_new_map[curr].next = old_new_map[curr.next] if curr.next in  old_new_map else None 
            old_new_map[curr].random = old_new_map[curr.random] if curr.random in  old_new_map else None

            curr = curr.next

        return old_new_map[head]
    


    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        if head == None:
            return None

        
        curr = head

        while curr != None:
            next_old = curr.next 
            curr.next = Node(curr.val,next=next_old)
            curr = next_old

        curr = head
        start = curr.next
        
        while curr != None :
            
            copy = curr.next
            next_node = copy.next
            
            if next_node:
                copy.next = next_node.next

            copy.random = curr.random.next if curr.random != None else None
              
            curr = next_node
            
        return start



head = [[7, None],[13,0],[11,4],[10,2],[1,0]]

start = Node(-1)
curr = start
map_node = {}

for i, node in enumerate(head):

    if node[1] == None:
        rand_node = None
    elif node[1] in map_node: 
        rand_node = map_node[node[1]] 
    else: 
        rand_node = Node(-1)
        map_node[node[1]]  =  rand_node  
    

    if i in map_node:
        new_node = map_node[i]
        if new_node.val == -1:
            new_node.val = node[0] 
            new_node.random = rand_node
    else:
        new_node = Node(node[0],random=rand_node) 
        map_node[i] = new_node

    curr.next = new_node
    curr = new_node

sol = Solution()
sol.copyRandomList(start.next)