from typing import List

class Solution:
    def singleNumber(self, nums: List[int]) -> int:

        bucket = [0] * 33
        unique = 0
        for num in nums:

            for i in range(32):

                bucket[i] += ((abs(num) & (1 << i)) > 0)

            if num < 0:
                bucket[32]+=1

        for i in range(32):

            if bucket[i] % 3 != 0:

                unique |= (1 << i)

        if bucket[32] % 3 != 0:
            unique = -unique      

        return unique
    
    def singleNumberCleanOptimal(self, nums: List[int]) -> int:
        once, twice = 0, 0  
        for num in nums:
            once = (once ^ num) & ~twice
            twice = (twice ^ num) & ~once
            
        return once

nums = [-2,-2,1,1,4,1,4,4,-4,-2]

sol = Solution()

res = sol.singleNumber(nums)
print(res)
