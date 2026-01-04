from typing import List

class Solution:

    def twoSum(self, nums: List[int], target: int) -> List[int]:

        complement = {}

        for idx, num in enumerate(nums):
            

            if (target - num) not in  complement:
                complement[(target - num)] = idx

        for idx, num in enumerate(nums):
            if num in complement and idx != complement[num]:
                return [idx,complement[num]]
    

nums = [3,2,4]
target = 6

sol = Solution()

res = sol.twoSum(nums,target)