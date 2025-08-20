from typing import List
from queue import PriorityQueue

class Solution:

    def isvalid(self, cell, rows,cols , matrix) -> bool:

        r, c = cell

        return -1 < r < rows and  -1 < c < cols and matrix[r][c] == -1
    
    def helper(self, priority: PriorityQueue, matrix, grid) -> int:

        rows = len(matrix)
        cols = len(matrix[0])

        while priority:

            t, cell = priority.get()
            r , c = cell
            
            if r == rows -1 and c == cols -1:
                return  t

            for dir_r, dir_c in [(r+1,c),(r-1,c),(r,c+1),(r,c-1)]:

                if self.isvalid((dir_r, dir_c),rows,cols, matrix):

                    if r == rows -1 and c == cols -1:
                        return  max(t, grid[dir_r][dir_c])

                    matrix[dir_r][dir_c] = max(t, grid[dir_r][dir_c])

                    priority.put(( matrix[dir_r][dir_c] ,(dir_r, dir_c)))


        return 0
    
    def swimInWater(self, grid: List[List[int]]) -> int:

        rows = len(grid)
        cols = len(grid[0])

        matrix = [ [-1 for _ in range(cols)] for _ in range(rows) ]

        pq = PriorityQueue()

        pq.put((grid[0][0], (0,0)))
        matrix[0][0] = grid[0][0]

        return self.helper(pq, matrix, grid)
    


grid=[[0,1],[2,3]]


res = Solution().swimInWater(grid)
print(res)