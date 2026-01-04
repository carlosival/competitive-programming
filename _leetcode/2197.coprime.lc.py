import math
from typing import List

class Solution:
    def replaceNonCoprimes(self, nums: List[int]) -> List[int]:

        
        stacki = []

        for num in nums:

            stacki.append(num)
            n = len(stacki)
            stop = False
            
            while n > 1 and not stop: 
                
                gcd = math.gcd(stacki[-2], stacki[-1])
            
                if gcd > 1:

                    stacki.append((stacki.pop() * stacki.pop()) // gcd)
                    n-=1
                else:
                    
                    stop = True
        
        return stacki
    
nums = [6,4,3,2,7,6,2]


res = Solution().replaceNonCoprimes(nums)
print(res)