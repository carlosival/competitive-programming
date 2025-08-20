import math
from typing import List

class Solution:
    def longestNiceSubarray(self, nums: List[int]) -> int:

        bucket = 0
        longest = 1

        left = 0
        right = 0


        for num in nums:

            while num & bucket != 0:
                bucket ^= nums[left]
                left+=1 


            right+=1

            bucket |= num

            longest = max(longest, right - left)



        return longest


nums = [1,3,8,48,10]

sol = Solution()

res = sol.longestNiceSubarray(nums)
print(res)