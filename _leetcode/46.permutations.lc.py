from typing import List

class Solution:
    def permutehelper(self, nums: List[int],picks,res,already):

        if len(nums) == len(picks):
            res.append(picks.copy())
            return

        for i in range(len(nums)):
            if not already[i]:
                picks.append(nums[i])
                already[i] = True
                self.permutehelper(nums,picks,res,already)
                picks.pop()
                already[i] = False


    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        pick = []
        already = [False] * len(nums)

        self.permutehelper(nums, pick, res, already)
 
        return res




nums = [1,2,2]
sol = Solution()
res = sol.permute(nums)

print(res)