from typing import List

class Solution:


    def subarraySum1(self, nums: List[int], k: int) -> int:
        n = len(nums)
        prefix = [0]* (n+1)
        prefix[-1] = 0
        hash_prefix = {0:1} 
        count = 0
        
        for idx, num in enumerate(nums):
            prefix[idx] = num + prefix[idx-1]
            

            if (prefix[idx] -k) in hash_prefix:
                count+= hash_prefix[prefix[idx] -k]

            if prefix[idx] in  hash_prefix:
                hash_prefix[prefix[idx]] +=1
            else:
                hash_prefix[prefix[idx]]  = 1 

        return count        

sol = Solution()

nums = [1,-1,0]
nums1 = [1,1,1]
k1 = 2
k = 0

res = sol.subarraySum(nums1,k1)
print(res)