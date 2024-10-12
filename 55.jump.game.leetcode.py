from typing import List

class Solution:

    def jumpHelper(self,curr_state,arr,already) -> bool:

        if curr_state == len(arr)-1:
                return True
   
        else:

            
            already.add(curr_state)

            for state in range( curr_state, curr_state + arr[curr_state] +1 ):
                if state not in already and state < (len(arr)):
                    if  self.jumpHelper(state,arr,already):
                         return True
                          
            return False


    def canJump(self, nums: List[int]) -> bool:

        return self.jumpHelper(0,nums,set())
    

nums = [3,2,1,0,4]

sol = Solution()
res = sol.canJump(nums)

print(res)