from typing import List

class Solution:
    def minimumArea(self, grid: List[List[int]]) -> int:

        rows = len(grid)
        cols = len(grid[0])


        row_limit_up = 0
        row_limit_down = rows - 1
        col_limit_left = 0
        col_limit_right = cols - 1

        stop = False
        while row_limit_up < rows and not stop:

            for c in range(cols): 
                if grid[row_limit_up][c] == 1:
                    stop = True
                    break
            if not stop:         
                row_limit_up +=1

        stop = False   
        while row_limit_down > -1 and not stop:

            for c in range(cols): 
                if grid[row_limit_down][c] == 1:
                    stop = True
                    break
            if not stop:          
                row_limit_down-=1


        stop = False
        while col_limit_left < cols and not stop:

            for r in range(rows): 
                if grid[r][col_limit_left] == 1:
                    stop = True
                    break
            if not stop:        
                col_limit_left +=1


        stop = False
        while col_limit_right > -1 and not stop:

            for r in range(rows): 
                if grid[r][col_limit_right] == 1:
                    stop = True
                    break
            if not stop:        
                col_limit_right -=1



        widt = col_limit_right - col_limit_left + 1
        height = row_limit_down - row_limit_up  + 1


        return widt * height
    

grid = [[1,0],[0,0]]


sol = Solution().minimumArea(grid)
print(sol)