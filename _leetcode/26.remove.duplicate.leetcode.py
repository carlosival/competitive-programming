from typing import List

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        prev_idx = 0
        idx = 1

        while idx < len(nums):

            if nums[idx] !=  nums[prev_idx]:
                nums[prev_idx + 1]  = nums[idx] 
                prev_idx+=1 
            
            idx+=1
                

        return prev_idx +1



sol = Solution()

arr = [0,0,1,1,1,2,2,3,3,4]

res = sol.removeDuplicates(arr)
print(arr)
print(res)

