from typing import List

class Solution:
    def subsetsHelper(self, nums: List[int], picks, idx, res):

        
        if idx == len(nums):  
            res.append(list(map( lambda i: nums[i], picks)))
            return
 

        #picks
        if idx == 0 or nums[idx-1] != nums[idx]  or (len(picks) > 0 and idx - picks[-1] == 1):
            picks.append(idx)
            self.subsetsHelper(nums,picks,idx+1,res)
            picks.pop()

        #don`t picks
        self.subsetsHelper(nums,picks,idx+1,res)
        
        
        
    
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        res = []
        picks = []
        nums.sort()
        self.subsetsHelper(nums,picks,0,res)

        return res
    