from typing import List

class Solution:

    def get_val(self, mid, matrix,row=-1, col=-1):
        if row > -1:
            return matrix[row][mid]
        if col > -1:
            return matrix[mid][col]

    def b_search(self, target, left, right, matrix, row=-1, col=-1):
  
        while left <= right:

            mid = (left + right )// 2
            mid_val = self.get_val(mid, matrix, row, col)
            
            if mid_val == target: 
                
                return True

            if  target > mid_val:

                left = mid + 1
            
            if  target < mid_val:
                
                right = mid - 1    

        return False
    
    
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        n = len(matrix)
        m = len(matrix[0])
        col = 0    
        for row in range(len(matrix)):
          if col < m and row < n: 
            if matrix[row][col] > target: return False    
            
            if self.b_search(target=target, left=col, right=len(matrix[0])-1, matrix=matrix, row=row) or self.b_search(target=target, left=row, right=len(matrix)-1, matrix=matrix, col=col):
                return True
            
            col+=1  

    
        return False
    

matrix = [[-1],[-1]]
target = 0

assert Solution().searchMatrix(matrix, target) is False