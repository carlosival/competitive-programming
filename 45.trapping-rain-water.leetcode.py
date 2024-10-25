from typing import List
import math
class Solution:
    def trap(self, height: List[int]) -> int:

        left = [0] * len(height)
        left[0] = height[0]
        #left_max = height[0]
        
        right = [0] * len(height)
        right[len(height)-1] = height[len(height)-1]
        #right_max = height[len(height)-1]

        idx = 1

        while idx < len(height):
            left[idx] = max(height[idx], left[idx-1])
            idx+=1
            
        idx = len(height)-2
        while idx > -1:
            right[idx] = max(height[idx], right[idx+1])
            idx-=1

        suma = 0

        for idx,val in enumerate(height):

            suma+= min(left[idx],right[idx]) - height[idx]

        return suma
    
height = [0,1,0,2,1,0,1,3,2,1,2,1]

sol = Solution()

res = sol.trap(height)
print(res)

        