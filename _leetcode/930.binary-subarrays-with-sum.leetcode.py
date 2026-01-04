from typing import List

class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:

        map_prefx = {0:1}

        prefix_sum = 0
        count = 0
        
        for num in nums:

            prefix_sum+=num
            complement = prefix_sum - goal
            
            if complement in map_prefx:
                count+= map_prefx[complement]

            if prefix_sum not in map_prefx:
                   map_prefx[prefix_sum] = 0

            map_prefx[prefix_sum] += 1


        return count



nums = [0,0,0,0,0]
goal = 0

sol = Solution()

res = sol.numSubarraysWithSum(nums,goal)
print(res)