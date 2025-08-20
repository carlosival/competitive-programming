from typing import List

class Solution:
    def minimumIndex(self, nums: List[int]) -> int:

        cand = -1
        count = 0


        for num in nums:

            if count == 0:
                cand = num
            
            if num == cand:
                count+=1
            else:
                count-=1


        votes = 0


        for num in nums:

            if num == cand:
                votes+=1
        
        prefix_dom = 0
        prefix_total = 0
        sufix_dom = votes
        sufix_total = len(nums)

        while prefix_total < len(nums):

            if prefix_dom > prefix_total//2 and sufix_dom > sufix_total//2:

                return prefix_total-1            

            if nums[prefix_total] == cand:
                prefix_dom+=1
                sufix_dom-=1

            

            prefix_total+=1
            sufix_total-=1

        return -1
    

nums = [2,1,3,1,1,1,7,1,2,1]

sol = Solution()
res = sol.minimumIndex(nums)

print(res)