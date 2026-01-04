from typing import List

class Solution:

    def dfs(self,heights,r,c,grid,res,seen):

        
        ocean_out = [0,0]
        
        for dir in [(-1,0),(0,-1),(1,0),(0,1)]:
            
            x, y = r + dir[0], c + dir[1]
            
            if x == -1 or y == -1:
                ocean_out[0] = 1 # Pacific Ocean
                continue

            if x == len(grid) or  y == len(grid[0]):
                ocean_out[1] = 1   # Atlantic Ocean                       
                continue
                
            if (x,y) in seen or heights[x][y] > heights[r][c]:
                continue

            seen.add((x,y))        

            result = self.dfs(heights,x,y,grid,res,seen) if not grid[x][y] else grid[x][y]

            ocean_out[0] = ocean_out[0] | result[0]
            ocean_out[1] = ocean_out[1] | result[1]

        grid[r][c] = ocean_out

        if grid[r][c] == [1,1]:
            res.append([r,c])

        return grid[r][c]

        
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        res = []

        grid = [[None for _ in range(len(heights[0]))] for _ in range(len(heights))]

        for r in range(len(heights)):
            for c in range(len(heights[0])):
                if grid[r][c] == None:
                    self.dfs(heights,r,c,grid,res,set([(r,c)]))

        return res
    

heights = [[10,10,10],[10,1,10],[10,10,10]]


sol = Solution()
res=sol.pacificAtlantic(heights)
print(res)