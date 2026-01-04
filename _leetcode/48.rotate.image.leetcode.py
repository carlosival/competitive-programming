from typing import List

class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """

        row = len(matrix)
        col = len(matrix[0])

        # transpose 
        r = 0
        c = 0
        
        while r < row:
            while c < col:
                
                # swap r,c with c,r
                
                tmp = matrix[r][c]
                matrix[r][c] = matrix[c][r]
                matrix[c][r] = tmp
                
                c+=1
                
            r += 1
            c = r   
        
        # reverse every row
        
        for row in matrix:
            i = 0
            j = col -1
            while i < j:
                tmp = row[i]
                row[i] = row[j]
                row[j] = tmp
            
                i+=1
                j-=1


matrix = [[1,2,3],[4,5,6],[7,8,9]]

sol = Solution()
sol.rotate(matrix)

print(matrix)