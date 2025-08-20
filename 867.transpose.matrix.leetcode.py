from typing import List

class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        
        row = len(matrix)
        col = len(matrix[0])

        res_matrix = [[0 for _ in range(row)] for _ in range(col)]

        for r in range(row):
            for c in range(col):
                res_matrix[c][r] = matrix[r][c]

        return res_matrix  
    

matrix = [[1,2,3],[4,5,6],[7,8,9]]

sol = Solution()
res = sol.transpose(matrix)