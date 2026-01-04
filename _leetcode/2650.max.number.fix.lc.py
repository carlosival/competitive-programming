import math
from typing import List

class Solution:

    def dfs(self, grid,r,c):

        cnt = grid[r][c]
        grid[r][c] = -1

        for dirc in [(r, c + 1), (r, c - 1), (r + 1, c),(r - 1, c)]:

            if  0 <= dirc[0] < len(grid) and 0 <= dirc[1] < len(grid[0]) and grid[dirc[0]][dirc[1]] > 0:
                
                
                cnt += self.dfs(grid, dirc[0], dirc[1])
                grid[dirc[0]][dirc[1]] = 0

                
        
        
        grid[r][c] = 0
        
        return cnt        



    def findMaxFish(self, grid: List[List[int]]) -> int:

        res = 0

        for r in range(len(grid)):
            for c in range(len(grid[0])):

                if grid[r][c] > 0:

                    res = max(res, self.dfs(grid,r,c))

        return res

grid = [[0,2,1,0],
        [4,1,1,3],
        [1,0,0,4],
        [0,3,2,0]]   

sol = Solution()

res = sol.findMaxFish(grid)

print(res)