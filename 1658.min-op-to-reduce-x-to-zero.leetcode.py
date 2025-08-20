import math
from typing import List

class Solution:
    
    
    def minOperations(self, nums: List[int], x: int) -> int:

        map_prefix = {}
        prefix_sum = 0
        max_sub_target = 0
        


        for i in range(len(nums)):
            prefix_sum+= nums[i]
            if prefix_sum == x:
                min_pre = min(min_pre, (i+1))
            if  i < len(nums)-1:   
                map_prefix[prefix_sum] = i

        for i in range(len(nums)-1,-1,-1):
            suffix_sum += nums[i]
            if suffix_sum == x:
                min_suf = min(min_suf, (len(nums)-i))
            if  i > 0:  
                map_suffix[suffix_sum] = i  

        sum_track = 0
        for i in range(len(nums)-1):  

            sum_track+=nums[i]  
            complement =  x - sum_track   
            if complement in  map_suffix:
                  min_pre_suf = min(min_pre_suf, (i + map_suffix[complement] +1))

        res = min(min_pre,min_suf,min_pre_suf) 

        return res if res != math.inf else -1         
    
nums = [1,1]
x = 3

sol = Solution()

res = sol.minOperations(nums, x)
print(res)