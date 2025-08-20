from typing import List
import math
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:


        m = len(matrix)
        n = len(matrix[0])

        left = 0
        right = m-1
        while left <= right:

            mid = (right + left) // 2    
            
            if matrix[mid][0] == target:
                return True
            elif matrix[mid][0] > target:
                right = mid-1

            else:
                left = mid + 1    

        if right == -1:
            return False
        
        row = min(left,right) # Always is right who holds row i looking for

        left = 0
        right = n-1
        while left <= right:

            mid = (right + left) // 2    
            
            if matrix[row][mid] == target:
                return True
            elif matrix[row][mid] > target:
                right = mid-1

            else:
                left = mid + 1    

        if right == -1:
            return False

        return False        
    


matrix = [[1]] 
target = 1

sol = Solution()
res = sol.searchMatrix(matrix,target)
print(res)