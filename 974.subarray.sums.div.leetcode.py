from typing import List

class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:

        prefixSum = 0
        prefixSumMod = 0
        prefixModMap = {0:0}
        count = 0
        
        for num in nums:
            prefixSum += num
            if prefixSum % k == 0:
                count+=1
            
            prefixSumMod =  (prefixSumMod + (num % k))% k

            if prefixSumMod in prefixModMap:

                count += prefixModMap[prefixSumMod]    
                prefixModMap[prefixSumMod] += 1
            
            else:
                
                prefixModMap[prefixSumMod] = 1 
        
        return count         


nums = [4,5,0,-2,-3,1]
k = 5

sol = Solution()
res = sol.subarraysDivByK(nums, k)

print(res)