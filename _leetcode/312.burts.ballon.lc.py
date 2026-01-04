from typing import List

class Solution:

    def helper(self,l,r, nums,dp):
        
        if l >= r:
            return 0

        if (l,r)in dp:
            return dp[(l,r)]    

        dp[(l,r)] = 0
        
        for k in range(l+1,r):

            dp[(l,r)] = max(dp[(l,r)], nums[l]* nums[k]* nums[r] + self.helper(l, k,nums,dp) + self.helper(k,r,nums,dp))

        return dp[(l,r)]


    def maxCoins(self, nums: List[int]) -> int:
        
        nums = [1] + nums + [1]
        r = len(nums)

        return self.helper(0,r-1,nums,{})