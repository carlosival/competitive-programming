from collections import deque
from typing import List



class Solution:
    
    
    def isValid(self, grid, nei):
        
        INF = 2147483647
        
        row, col = nei

        return    -1 < row < len(grid) and -1 < col < len(grid[0]) and grid[row][col] == INF


    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        n = len(grid)
        m = len(grid[0])
        queue = deque()
        
        for r in range(n):
            for c in range(m):
                if grid[r][c] == 0:
                    queue.append((r,c))
        dst = 0
        while queue:

            l_proc = len(queue)

            for _ in range(l_proc):
                row, col = queue.popleft()
                grid[row][col] = dst

                for dir in [(-1,0),(1,0),(0,-1),(0,1)]:

                    nei = (row+dir[0],col+dir[1])

                    if self.isValid(grid,nei):

                        queue.append(nei)
                        grid[nei[0]][nei[1]] = -2

            dst+=1
        


input = [
  [2147483647,-1,0,2147483647],
  [2147483647,2147483647,2147483647,-1],
  [2147483647,-1,2147483647,-1],
  [0,-1,2147483647,2147483647]
]


sol = Solution()

res = sol.islandsAndTreasure(input)


print(input)