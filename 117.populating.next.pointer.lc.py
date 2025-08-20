from collections import deque

# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


class Solution:
    def connect(self, root: 'Node') -> 'Node':

        if not root:
            return root

        cant_pop = 1    
        dq = deque()
        dq.append(root)

        while dq:
            curr_level_cant = 0

            while cant_pop > 0:

                node = dq.popleft()
                cant_pop-=1
                if dq and cant_pop != 0: node.next= dq[0]

                if node.left: 
                    curr_level_cant+=1
                    deque.append(node.left)

                if node.right: 
                    curr_level_cant+=1
                    deque.append(node.right)

            cant_pop = curr_level_cant     

        return root  