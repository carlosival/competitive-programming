from typing import List

class Solution:
    
    INIT_DIRS = [(-1, -1), (-1, 1), (1, 1), (1, -1)]

    

    def next_states(self, state, matrix, prev, rows, cols):
        
        i, j, t, flow = state
        
        res = []
   
        if flow == -1: 

            dirs = [
                ( i + self.INIT_DIRS[0][0], j + self.INIT_DIRS[0][1], 0, 0),
                ( i + self.INIT_DIRS[1][0], j + self.INIT_DIRS[1][1], 0, 1),
                ( i + self.INIT_DIRS[2][0], j + self.INIT_DIRS[2][1], 0, 2),
                ( i + self.INIT_DIRS[3][0], j + self.INIT_DIRS[3][1], 0, 3)
            ]
        
        else: 

            dirs = [
                ( i + self.INIT_DIRS[flow%4][0] ,j + self.INIT_DIRS[flow%4][1] , t,flow),
                ( i + self.INIT_DIRS[(flow+1)%4][0], j + self.INIT_DIRS[(flow+1)%4][1],t+1, flow+1)
            ]

        for dir_i, dir_j, nt, new_flow in dirs:
            
            if -1 < dir_i < rows and -1 < dir_j < cols and nt < 2 and prev + matrix[dir_i][dir_j] == 2:
                res.append((dir_i, dir_j, nt, new_flow))
        
        return res

    
    def dfs(self,state,tabular,matrix, rows, cols):
        
        i, j , t, flow = state
        idx = flow * 2 + t if flow != -1 else -1

        if tabular[i][j][idx] != -1:
            return tabular[i][j][idx]
    
        prev = 0 if flow == -1 else matrix[i][j]
        
        tabular[i][j][idx] = 0
        
        for next_state in self.next_states(state, matrix, prev, rows, cols):

            tabular[i][j][idx] = max(tabular[i][j][idx], self.dfs(next_state, tabular, matrix, rows, cols))    

        tabular[i][j][idx]+=1
    
        return tabular[i][j][idx]


    
    def lenOfVDiagonal(self, grid: List[List[int]]) -> int:

        max_lenght = 0
        
        rows = len(grid)
        cols = len(grid[0])
        tabular =[[ [-1] * 10  for _ in range(cols)] for _ in range(rows)] # Flatten dimension
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                   max_lenght = max(max_lenght, self.dfs((i, j, 0, -1), tabular, grid, rows, cols)) 

        return max_lenght
    

grid = [[2,2,1,2,2],[2,0,2,2,0],[2,0,1,1,0],[1,0,2,2,2],[2,0,0,2,2]]


res = Solution().lenOfVDiagonal(grid)
print(res)
        