from typing import List
import math

class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], k: int) -> int:

        map_num2_k = {}
        count = 0
        

        for num in nums2:

            key = num*k

            if key not in map_num2_k:
                map_num2_k[key] = 0
            map_num2_k[key]+=1   


        for num in nums1:
            for factor in range(1,math.sqrt(num)+1): 
                if num % factor == 0:

                    factor_complement = num // factor


                    if factor in map_num2_k:
                        count+= map_num2_k[factor]

                    if factor_complement != factor and factor_complement in map_num2_k:
                        count+= map_num2_k[factor_complement]


        return count
            

               

