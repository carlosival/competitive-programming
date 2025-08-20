from typing import List

class Solution:
    def next_states(self, state, grid, m, n, stack, already): # Push the next state directly into stack
 
        dirs = [(0,1), (0,-1), (-1, 0), (1, 0)]

        for dir in dirs:
            next_state = (dir[0] +  state[0], dir[1] + state[1])

            if  (next_state[0],next_state[1]) not in already and -1 < next_state[0] < m and  -1 < next_state[1] < n and grid[next_state[0]][next_state[1]] == 'O':
                
                stack.append(next_state)


    
    def dfs(self,grid: List[List[str]], stack:list , path ,already:set):
        
        touch = False
        m = len(grid)
        n = len(grid[0])
        while stack:

            curr_state = stack.pop()
            already.add(curr_state)
            path.add(curr_state)

            if not touch and  curr_state[0] == 0 or curr_state[0] == m-1 or curr_state[1] == 0 or curr_state[1] == n-1:
                    touch = True

            
            self.next_states(curr_state,grid,len(grid),len(grid[0]), stack, already) # Push the next state directly into stack
            
        return touch        
    
    def solve(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        already = set()
        stack = []
        for r in range(len(board)):
            for c in range(len(board[0])):
                path = set()
                if (r,c) not in already and board[r][c] == 'O':
                    stack.append((r,c))
                    if not self.dfs(board,stack,path,already): # if the island don't touch border disapear
                        for square in path:
                            board[square[0]][square[1]] = 'X'
                        
        
    
board = [["O","X","O"],["X","O","X"],["O","X","O"]]

sol = Solution()
sol.solve(board)