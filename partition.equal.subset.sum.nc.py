from typing import List

class Solution:

    def dfsNaive(self, id, arr,target):

        if id == len(arr) or target < 0:
            return False
        if target == 0:
            return True

        return self.dfs(id+1,arr,target) or self.dfs(id+1,arr,target-arr[id]) 

    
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

    def subset_sum_target(self, arr, target):

        return self.dfs(0,arr,target,{})

    def canPartition(self, nums: List[int]) -> bool:

        total = sum(nums)

        if total % 2 != 0:
            return False
        
        return self.subset_sum_target(nums,total//2)