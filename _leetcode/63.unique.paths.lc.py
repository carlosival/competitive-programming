from typing import List

class Solution:

    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:


        def dfs(curr_state, goal, alreadyPath, obstacleGrid):

            if curr_state[0] >= len(alreadyPath) or curr_state[1] >= len(alreadyPath[0]) or obstacleGrid[curr_state[0]][curr_state[1]] == 1: # Invalidad state return 0
                return 0

            if curr_state == goal:
                return 1

            if alreadyPath[curr_state[0]][curr_state[1]] == 0:
                    
                alreadyPath[curr_state[0]][curr_state[1]] = dfs((curr_state[0]+1,curr_state[1]),goal,alreadyPath,obstacleGrid) + dfs((curr_state[0],curr_state[1]+1),goal,alreadyPath,obstacleGrid)

            
            return alreadyPath[curr_state[0]][curr_state[1]]


        m = len(obstacleGrid)
        n = len(obstacleGrid[0])

        board = [[0 for _ in range(n)] for _ in range(m)]

        dfs((0,0),(m-1,n-1),board,obstacleGrid)

        return board[0][0]
    

obstacleGrid = [[0,0,0],[0,1,0],[0,0,0]]

sol = Solution()
res = sol.uniquePathsWithObstacles(obstacleGrid)