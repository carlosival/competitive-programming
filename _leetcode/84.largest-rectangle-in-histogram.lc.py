from typing import List
import math

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
 
        largest = 0
        monostack = [-1]
        n = len(heights)

        for i in range(n):

            while len(monostack) > 1  and heights[monostack[-1]] > heights[i]:

                height = heights[monostack.pop()]
                width =  i - monostack[-1] -1
                
                largest = max(largest,height*width)
                
            monostack.append(i)

        while len(monostack) > 1 :
            height = heights[monostack.pop()]
            width =  n - monostack[-1] -1  
            largest = max(largest,height*width) 

        return largest


heights = [2,1,5,6,2,3]
sol = Solution()

res = sol.largestRectangleArea(heights)