from typing import List

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        limit = 2
        count = 1
        prev_idx = 0
        idx = 1


        while idx < len(nums):

            if nums[prev_idx] != nums[idx]:
                nums[prev_idx +1]  = nums[idx]
                count=1
                prev_idx+=1
            else:
                count+=1
                if  count  <= limit:
                    nums[prev_idx +1]  = nums[idx]
                    prev_idx+=1



            idx+=1   

        return prev_idx + 1    
    


nums = [1,1,1,2,2,3]
sol = Solution()
res = sol.removeDuplicates(nums)
print(res)
