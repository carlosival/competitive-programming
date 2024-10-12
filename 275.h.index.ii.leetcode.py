import math
from typing import List

class Solution:
    def hIndexV1(self, citations: List[int]) -> int:

        sorted_desc = sorted(citations, reverse=True) # Try doing without reverse sorting

        left = 0
        right = len(sorted_desc)-1


        while left <= right:

            middle = math.ceil((left + right)/2)

            if sorted_desc[middle] >= middle + 1:
                    left = middle + 1

            else:
                    right = middle - 1



        return left
    

    def hIndexIterativo(self, citations: List[int]) -> int:

        res = 0

        for idx, citation in enumerate(citations):

            if citation == len(citations) - idx:
                return citation

            else: 
                if len(citations) - idx  <= citation:
                    res = max(res,len(citations) - idx)
                else: 
                    res = 0
  

        return res



    def hIndex(self, citations: List[int]) -> int:


              
        left =  0
        right = len(citations) - 1
        s = 0

        while left <= right:

            middle = math.ceil((left + right)/2)

            if len(citations) - middle == citations[middle]:
                return citations[middle]
            
            else: 

                if  len(citations) - middle <= citations[middle]:  
                   
                    right = middle - 1
                    s = max(s, len(citations) - middle)          
                    
                else:
                 
                    left = middle + 1 
                    
                    

        return s


citations = [0,1,3,5,6]
citations2 = [1,2,100]
citations0 = [0]
citatione = [11,15]
citations100 = [100]
sol = Solution()

res = sol.hIndex(citations100)

print(res)