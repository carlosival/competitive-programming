from typing import List
import math

class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:


        def dfs(curr_state, goal, grid, alreadyPath):

            if curr_state[0] >= len(alreadyPath) or curr_state[1] >= len(alreadyPath[0]): # Invalidad state return inf
                return math.inf

            if curr_state == goal:
                return grid[curr_state[0]][curr_state[1]]

            if alreadyPath[curr_state[0]][curr_state[1]] == 0:
                    
                alreadyPath[curr_state[0]][curr_state[1]] = grid[curr_state[0]][curr_state[1]] + min(dfs((curr_state[0]+1,curr_state[1]),goal,grid,alreadyPath) , dfs((curr_state[0],curr_state[1]+1),goal,grid,alreadyPath))

            
            return alreadyPath[curr_state[0]][curr_state[1]]


        m = len(grid)
        n = len(grid[0])       

        if m == n == 1:
            return grid[0][0]

        board = [[0 for _ in range(n)] for _ in range(m)]

        dfs( (0,0), (m-1,n-1), grid ,board)

        return board[0][0]