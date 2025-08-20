from typing import List

# Try sort Solution
class Solution:
    def permuteHelper(self, nums: List[int], picks,res, already):

            if len(nums) == len(picks):
                res.add(tuple(picks))
                return

            for i in range(len(nums)):
                if not already[i]:
                    picks.append(nums[i])
                    already[i] = True
                    self.permuteHelper(nums,picks,res,already)
                    picks.pop()
                    already[i] = False


    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        
        res = set()
        pick = []
        already = [False] * len(nums)

        self.permuteHelper(nums, pick, res, already)
            
        return list(map(lambda x: list(x), res))