from typing import List
import math
class Solution:

    def dfs(self, i_curr , i_last, nums):

        if i_curr == len(nums):
           return
        
        lis = self.dfs(i_curr + 1, i_last)
            
        if i_last !=-1 and nums[i_curr] < nums[i_last]:
        

        return lis


    def lengthOfLIS(self, nums: List[int]) -> int:

        self.dfs(0,nums,[])
        

nums = [9,1,4,2]

sol = Solution()
sol.lengthOfLIS(nums)
