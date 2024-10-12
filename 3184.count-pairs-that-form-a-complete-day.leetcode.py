from typing import List
class Solution:
    def countCompleteDayPairsSol(self, hours: List[int]) -> int:
        from collections import defaultdict
        remainder_count = defaultdict(int)
        count = 0
        for hour in hours:
            remainder = hour % 24
            if remainder == 0:
                count += remainder_count[0]
            else:
                count += remainder_count[24 - remainder]
            remainder_count[remainder] += 1
        return count
    


    def countCompleteDayPairs(self, hours: List[int]) -> int:
        
        map_complement = {}
        count = 0
        # Prepared complement map
        for hour in hours:
            remainder = hour % 24

            if remainder == 0:
               if 0 in map_complement:
                    map_complement[0] += 1 
               else: 
                    map_complement[0] = 1
            else:
                 
                if  (24 - remainder) in map_complement:
                    map_complement[(24 - remainder)] += 1

                else:
                    map_complement[(24 - remainder)] = 1


        for  hour in hours:

            remainder = hour % 24

            if remainder == 0:  
                if map_complement[0] > 1:
                    count =1
                
            else: 
                if hour in map_complement:
                    count+=1

        return count

hours = [12,12,30,24,24]
hours1 = [72,48,24,3]
sol = Solution()
res = sol.countCompleteDayPairs(hours1)
print(res)