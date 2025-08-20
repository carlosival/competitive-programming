import math

class Solution:
    def uniquePathsCombinatorics(self, m: int, n: int) -> int:
   
        per_right = n-1
        per_down = m -1
        steps = per_right + per_down
        pertotal = 1
        perright = 1
        perdown = 1
        
        for step in range(steps,0,-1):
            pertotal*=step
            if step <= per_down:
                perdown*=step
            if step <= per_right: 
                perright*=step

        return pertotal // (perdown * perright)

    def uniquePathsCombinatoricsOptimization(self, m: int, n: int) -> int:
   
        per_right = n-1
        per_down = m -1
        idx = min(per_right,per_down)
        steps = per_right + per_down
        pertotal = 1
        per_low = 1

        
        while idx > 0:
            pertotal*= steps
            per_low*= idx

            idx-=1
            steps-=1

        return pertotal // per_low
    
    def uniquePathsDP(self, m: int, n: int) -> int:

        board = [[1 for _ in range(n)] for _ in range(m)]

        for row in range(1,m):
            for col in range(1,n):
                board[row][col] = board[row][col-1] + board[row-1][col]

        return board[m-1][n-1]
    
    def uniquePathsDPBackaguard(self, m: int, n: int) -> int:

        board = [[1 for _ in range(n)] for _ in range(m)]

        for row in range(m-2,-1,-1):
            for col in range(n-2,-1,-1):
                board[row][col] = board[row][col+1] + board[row+1][col]

        return board[0][0]

    def uniquePathsDPDFS(self, m: int, n: int) -> int:

        def dfs(curr_state, goal, alreadyPath):

            if curr_state[0] >= len(alreadyPath) or curr_state[1] >= len(alreadyPath[0]): # Invalidad state return 0
                return 0

            if curr_state == goal:
                return 1

            if alreadyPath[curr_state[0]][curr_state[1]] == 0:
                    
                alreadyPath[curr_state[0]][curr_state[1]] = dfs((curr_state[0]+1,curr_state[1]),goal,alreadyPath) + dfs((curr_state[0],curr_state[1]+1),goal,alreadyPath)

            
            return alreadyPath[curr_state[0]][curr_state[1]]

        board = [[0 for _ in range(n)] for _ in range(m)]

        dfs((0,0),(m-1,n-1),board)

        return board[0][0]

    def uniquePathsDPBactracking(self, m: int, n: int) -> int:
        
        def helper(curr_state, goal, alreadyPath):

            
            if curr_state == goal:
                return 1

            states = [ ]

            if curr_state[0] + 1 < len(alreadyPath):
                states.append(( curr_state[0] + 1, curr_state[1] ))
            
            if curr_state[1] + 1 < len(alreadyPath[0]): 
                states.append(( curr_state[0], curr_state[1] + 1 ))

            for state in states:

                if alreadyPath[state[0]][state[1]] == 0:
                    
                    alreadyPath[curr_state[0]][curr_state[1]] += helper(state,goal,alreadyPath) 

                else:
                    alreadyPath[curr_state[0]][curr_state[1]] += alreadyPath[state[0]][state[1]]

            return alreadyPath[curr_state[0]][curr_state[1]]


            

        board = [[0 for _ in range(n)] for _ in range(m)]

        helper((0,0),(m-1,n-1),board)

        return board[0][0]


m = 3
n = 7

sol = Solution()
res = sol.uniquePathsDPBactracking(m,n)
print(res)


                   

