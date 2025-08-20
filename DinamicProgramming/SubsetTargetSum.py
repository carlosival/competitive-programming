from typing import List

class Solution:

    def dfs(self, suffidx,arr,target,dp):

        if (suffidx, target) in dp:
            return dp[(suffidx, target)]

        if target == 0:
            return True
        if suffidx == len(arr):
            return False
        
        no_choice = self.dfs(suffidx+1,arr,target,dp)

        if no_choice:
            dp[(suffidx, target)] = True
            return no_choice


        if target >= arr[suffidx]:
            choice = self.dfs(suffidx+1,arr,target-arr[suffidx],dp)

            if choice:
                dp[(suffidx, target)] = True
                return choice
        
        
        dp[(suffidx, target)] = False

        return False

    def subset_sum_target( self, arr: List[int],target: int)-> bool:

        return self.dfs(0, arr,target,{})