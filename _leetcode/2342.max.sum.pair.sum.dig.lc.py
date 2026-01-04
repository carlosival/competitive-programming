
from typing import List

class Solution:

    def sumDigit(self, number: int) -> int:
        
        a = number
        suma = 0
        
        while a != 0:

            suma += (a % 10)

            a = a // 10

        return suma

    
    def maximumSum(self, nums: List[int]) -> int:


        pairs = {}
        max_pair = -1
        
        for num in nums:

            key = self.sumDigit(num)

            if key not in pairs:

                pairs[key] = num

            else:

                max_pair = max(pairs[key] + num,  max_pair ) 

                if num > pairs[key]:
                    
                    pairs[key] = num

        return max_pair
    

nums = [10,12,19,14]


sol = Solution()

res = sol.maximumSum(nums)

print(res)