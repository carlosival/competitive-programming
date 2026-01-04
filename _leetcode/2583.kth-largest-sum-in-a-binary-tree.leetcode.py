from typing import Optional
from queue import PriorityQueue, Queue

# Definition for a binary tree node.
class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right

class Solution:
    def kthLargestLevelSum(self, root: Optional[TreeNode], k: int) -> int:

        if root == None:
            return -1


        pq = PriorityQueue()
        queue = Queue()

        queue.put(root)

        while not queue.empty():
            cantoprocess = queue.qsize()
            level_sum = 0
            
            while cantoprocess > 0:

                node = queue.get()
                
                if node.left != None:
                    queue.put(node.left)

                if node.right != None:
                    queue.put(node.right)

                level_sum += node.val
                cantoprocess-=1

            # Insert in priority queue
            if pq.qsize() < k:
                pq.put((level_sum,level_sum))  
            else:
                if pq.queue[0][1] < level_sum:
                    pq.get()
                    pq.put((level_sum,level_sum))     

        
        return -1 if pq.qsize() < k else pq.queue[0][1]
    




def from_arr_to_tree(arr,i):
    if i > (len(arr)-1):
        return None
    
    root = TreeNode()
    root.val = arr[i] if arr[i] != 'null' else None

    root.left = from_arr_to_tree(arr,(i*2+1))
    root.right = from_arr_to_tree(arr,(i*2+2))

    return root

root = [5,8,9,2,1,3,7,4,6]
k = 2

start = from_arr_to_tree(root,0)

sol = Solution()
res = sol.kthLargestLevelSum(start, k)
print(res)