from typing import List
import math
class Solution:


    """ def bitmasking(self, nums)->List[List[int]]:

        n = len(nums)
        pwrset = []    
        limit = 1 << n
        
           
        for i in range(limit):
            
            mask = 1 << (n-1)
            subset = []
            j = 0
            while mask:

                if i & mask == mask:
                    subset.append(nums[j])
                mask >>= 1
                j+=1
            
            pwrset.append(subset)        

        return pwrset """


    def helper_subset(self, start,nums,picks, res):
       

        res.append(picks[::])
            

        for i in range(start, len(nums)):

            picks.append(nums[i])
            self.helper_subset(i+1,nums,picks,res)
            picks.pop()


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
        
        
        
    
    def subsets(self, nums: List[int]) -> List[List[int]]:
        pw_set = []
        picks = []
        self.helper_subset(0,nums,picks,pw_set)
        return pw_set
        """ res = []
        picks = []
        nums.sort()
        self.subsetsHelper(nums,picks,0,res)

        return res """
    

nums = [1,2,3]

sol = Solution()

res = sol.subsets(nums)
print(res)