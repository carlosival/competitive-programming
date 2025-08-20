from typing import List

class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:

        max_num = max(nums)
        count = 0
        n = len(nums)
        left = 0
        cnt_sub = 0
        
        for right in range(n):
        
            if nums[right] == max_num:
                count+= 1

            while left <= right and count == k:
                
                cnt_sub+= (n - right + 1)

                if nums[left] == max_num:
                    count-=1
                
                left+=1 

        return cnt_sub