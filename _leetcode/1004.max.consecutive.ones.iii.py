from typing import List

class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:

        n = len(nums)
        max_consecutives = 0
        left = 0
        ones = 0
        
        for i in range(n):

            if nums[i] == 1:
                    ones+=1
            
            while left <= i and i - left + 1 - ones > k:

                if nums[left] == 1:
                    ones -= 1

                left+=1

        
            max_consecutives = max(max_consecutives, i - left + 1)

        return max_consecutives