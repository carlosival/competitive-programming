from typing import List
from collections import Counter
import math

class Solution:
    def numberOfPairsBruteForce(self, nums1: List[int], nums2: List[int], k: int) -> int:
        count = 0
        n = len(nums1)
        m = len(nums2)
        for i in range(n):
            for j in range(m):
               if nums1[i] % (nums2[j] * k) == 0:
                    count+=1   


        return count 
    


    def numberOfPairs(self, nums1: List[int], nums2: List[int], k: int) -> int:
        
        map_num2 = Counter(nums2)
        count = 0
        # get factor of every number in n1

        for num in nums1:
            if num % k == 0:
                i = num // k
                for factor in range(1, int(math.sqrt(i))+1):
                    
                    if i % factor == 0 and factor*k <= num: 
                        
                            if factor in map_num2:
                                count+= map_num2[factor]
                        
                            factor_complement = i // factor
                                    

                            if factor != factor_complement and factor_complement *k <= num and factor_complement in map_num2:
                                count+= map_num2[factor_complement]


        return count


nums1 = [1,3,4]
nums2 = [1,3,4]
k = 1

nums12 = [1,2,4,12]
nums22 = [2,4]
k2 = 3

nums13 = [8]
nums23 = [2]
k3 = 4

nums14 = [9,2]
nums24 = [2,4]
k4 = 1

sol = Solution()
res = sol.numberOfPairs(nums14,nums24,k4)
print(res)