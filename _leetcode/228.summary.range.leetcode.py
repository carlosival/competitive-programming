from typing import List

class Solution:
    
    def summaryRanges(self, nums: List[int]) -> List[str]:
        output = []

        start_idx = 0
        idx = 0
        while idx < len(nums):
                if idx+1 < len(nums) and nums[idx] + 1 ==  nums[idx+1]:
                    idx+=1
                    
                else:
                    #Close
                    start = ""
                    if start_idx == idx:
                        start = str(nums[start_idx])
                        start_idx = idx+1
                    else:    
                        start+= str(nums[start_idx]) + "->" + str(nums[idx])  
                        start_idx = idx+1
                    
                    output.append(start)    
                    idx+=1


        return output
    


nums = [0,2,3,4,6,8,9]

sol = Solution()
res = sol.summaryRanges(nums)