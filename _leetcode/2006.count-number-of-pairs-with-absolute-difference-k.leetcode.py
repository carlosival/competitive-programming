from typing import List
from collections import Counter

class Solution:
    def countKDifference(self, nums: List[int], k: int) -> int:
        map_ocurrence = Counter(nums)
        count = 0
        
        for num in nums:
            
            if (num-k) in map_ocurrence:
                count+= map_ocurrence[(num-k)]

            if (num+k) in map_ocurrence: 
                count+= map_ocurrence[(num+k)]


        return count//2 