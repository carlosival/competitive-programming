from typing import List
from queue import PriorityQueue

class Solution:

    def prepared_hash_set(self, arr:List[int]) -> dict:

        mapset = {}

        for idx, num in enumerate(arr):

            if num not in mapset:
                mapset[num] = set()

            mapset[num].add(idx)       

        return mapset


    def jumpHelper(self, arr:List[int], already:set, actions:PriorityQueue, hash_set: dict) -> int:

        while not actions.empty():
            

            _, action = actions.get()
                
            curr_state, count = action
                
            if curr_state == len(arr)-1:
                return count
   
        
            already.add(curr_state)

            # Add First All Jump and remove entry in the map

            if arr[curr_state] in hash_set:
                for action in hash_set[arr[curr_state]]:
                    if action == len(arr)-1:
                        return count+1
                    if action not in already and action:
                        h_heuristic = ((count+1) /(action +1)) + count+1
                        actions.put((h_heuristic,(action,count+1)))
                    
            hash_set[arr[curr_state]].clear()

            forward = curr_state + 1
            backguard = curr_state - 1

            

            if forward not in already and forward < len(arr):
                if forward == len(arr)-1:
                    return count+1
                f_heuristic = ((count+1) /(forward +1)) + count+1
                actions.put((f_heuristic,(forward,count+1)))  

            if  backguard not in already and backguard > -1:
                if backguard == len(arr)-1:
                    return count+1
                b_heuristic = ((count+1) /(backguard +1)) + count+1
                actions.put((b_heuristic,(backguard,count+1)))

            
                    
        return 0


    def minJumps(self, arr: List[int]) -> int:

        map = self.prepared_hash_set(arr)
        pq = PriorityQueue()
        pq.put((0,(0,0)))
        

        return self.jumpHelper(arr,set(),pq,map)
    


arr1 = [7,7,7,7,7,7,7,7,1,1,1,1,11]
sol = Solution()

res = sol.minJumps(arr1)

print(res)