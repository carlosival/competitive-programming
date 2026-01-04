from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:

        left = 0
        right = len(height)-1

        most_water = 0

        while left < right:


            lowest = left if height[left] < height[right] else right

            curr_water = height[lowest] * (right - left)   

            most_water = max(most_water,curr_water) 

            if lowest == left:
                idx = left+1 
                while idx <= right and height[left] > height[idx]:
                    idx+=1
                left = idx    
            else:
                idr = right-1 
                while idr >= left and height[right] > height[idr]:
                    idr-=1
                
                right = idr

        return  most_water  
    

sol = Solution()
height = [1,8,6,2,5,4,8,3,7]
res = sol.maxArea(height)