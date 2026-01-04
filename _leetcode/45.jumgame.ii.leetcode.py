from typing import List
from collections import deque
from queue import PriorityQueue

class Solution:
    # Recursion style maximum recursion depth exceeded while calling a Python object
    def jumpHelper(self, arr:List[int], already:set, actions:PriorityQueue) -> bool:

        if len(actions) == 0:
            return 0

        _, action = actions.get()
        
        curr_state, count = action

        if curr_state == len(arr)-1:
                return count
   
        else:

            
            already.add(curr_state)

            for action in range( curr_state+1, curr_state + arr[curr_state] +1 ):
                if action not in already and action < (len(arr)):
                    actions.put((-(action+count+1),(action,count+1)))
                    
            return self.jumpHelper(arr,already,actions)   


    # To Many Actions BFS Memory LImit Exceed
    def jumpHelperIterativo(self, arr:List[int], already:set, actions:PriorityQueue) -> bool:


        while not actions.empty():
            
            _, action = actions.get()
        
            curr_state, count = action
                
            if curr_state == len(arr)-1:
                return count
   
        
            already.add(curr_state)

            for action in range( curr_state+1, curr_state + arr[curr_state] +1 ): 
                if action == len(arr)-1: # if i find the final state return directly
                    return count+1
                if action not in already and action < (len(arr)):
                    actions.put((-(action+arr[action]),(action,count+1)))
                    
        return 0           
            
    
    def jump(self, nums: List[int]) -> int:
         
        deq = PriorityQueue() 
        deq.put((0,(0,0)))
        return self.jumpHelperIterativo(nums,set(),deq)
    

nums = [2,3,1,1,4]
nums1 = [2,3,0,1,4]
nums3 = [5,8,1,8,9,8,7,1,7,5,8,6,5,4,7,3,9,9,0,6,6,3,4,8,0,5,8,9,5,3,7,2,1,8,2,3,8,9,4,7,6,2,5,2,8,2,7,9,3,7,6,9,2,0,8,2,7,8,4,4,1,1,6,4,1,0,7,2,0,3,9,8,7,7,0,6,9,9,7,3,6,3,4,8,6,4,3,3,2,7,8,5,8,6,0]

sol = Solution()
res = sol.jump(nums3)

print(res)