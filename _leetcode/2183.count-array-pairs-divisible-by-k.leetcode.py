import math
from typing import List
class Solution:
    def countPairs(self, nums: List[int], k: int) -> int:
        
        n = len(nums)

        if k == 1:
            return (n * (n-1))//2


        map_gcd = {}
        count = 0    
        
        # Count all divisor

        for num  in nums:
            
            gcd = math.gcd(num, k)
            
            missing_factors = k//gcd
                
            if missing_factors in map_gcd:
                count+= map_gcd[missing_factors]

            for fact in range(1, int(math.sqrt(gcd)+1)):
                if gcd % fact == 0:    
                    complement = gcd // fact

                    if fact not in  map_gcd:
                        map_gcd[fact] = 0
                    
                    map_gcd[fact] += 1


                    if  complement not in  map_gcd:
                        map_gcd[complement] = 0
                    
                    if fact != complement:
                        map_gcd[complement] += 1

       
        return count
             

        

            

nums19 =[5,9,5,5,10,9,2,6,7] #Expect 21 
k19 = 2

nums18 =[5,8]
k18 = 1
        
nums14 = [8,10,2,5,9,6,3,8,2] # Expect 18
k14 = 6

nums12 = [3,3,3,5,3,3,5,5] # Expect 15
k12 = 15


nums = [100,17,3,77,64,74,11,43,10,37]
k = 20

nums13 = [1,2,3,4,5] # Expect 5
k13 = 2

sol = Solution()
res = sol.countPairs(nums14, k14)
print(res)