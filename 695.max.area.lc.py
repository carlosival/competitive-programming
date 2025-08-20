from typing import List

class Solution:

    def next_states(self, state, grid, m, n, stack): # Push the next state directly into stack
           
        dirs = [(0,1), (0,-1), (-1, 0), (1, 0)]

        for dir in dirs:
            next_state = (dir[0] +  state[0], dir[1] + state[1])

            if -1 < next_state[0] < m and  -1 < next_state[1] < n and grid[next_state[0]][next_state[1]] == 1:
                stack.append(next_state)
                grid[next_state[0]][next_state[1]] = -1

    def dfs(self, grid: List[List[str]], stack:list ):
        count = 0
        while stack:

            curr_state = stack.pop()
            count+=1
            
            self.next_states(curr_state, grid,len(grid), len(grid[0]), stack) # Push the next state directly into stack
            grid[curr_state[0]][curr_state[1]] = 0

        return count
    
    
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        stack = []
        max_area = 0

        for r in range(len(grid)):
            for c in range(len(grid[0])):

                if grid[r][c] == 1:
                    stack.append((r,c))    
                    max_area = max(max_area,self.dfs(grid, stack))


        return max_area
    

grid = [[1,1,0,0,0],[1,1,0,0,0],[0,0,0,1,1],[0,0,0,1,1]]

sol = Solution()

sol.maxAreaOfIsland(grid)