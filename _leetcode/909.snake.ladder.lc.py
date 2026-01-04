from typing import List

from collections import deque
import math


class SolutionCopy:
    
        def snakesAndLadders(self, board: List[List[int]]) -> int:
            n=len(board)
            start, end =1,n*n
            visited=set()
            queue=deque()
            queue.append((start,0))                                #initial state before throwing dice
            
            #the purpose of this function is to give row and column value of a cell after adding a move comes on dice
            def find_coordinates(current_position):
                row = n - 1 - (current_position - 1) // n          #normal calculation to find row number of a cell
                col = (current_position - 1) % n                   #normal calculation to find column number of a cell
                if row % 2 == n % 2:                               #board is in  Boustrophedon style so handle it we are checking this condition
                    return (row, n - 1 - col)
                else:
                    return (row, col)

            while queue:
                curr_pos, steps=queue.popleft()
                if curr_pos == end:                                         #when player reaches at end, return steps 
                    return steps

                for dice in range(1,7):                                     #iterating on all numbers of dices
                    if curr_pos + dice >end:                                #not valid position to move
                        break
                    next_row, next_col = find_coordinates(curr_pos + dice)  #got coordinates of row and column
                    if (next_row, next_col) not in visited:                 #checking that cell is already not visited
                        visited.add((next_row, next_col))
                        if board[next_row] [next_col]!=-1:                  #if there is ladder
                            queue.append((board[next_row][next_col],steps+1))
                        else:
                            queue.append((curr_pos + dice,steps+1))
            return -1
        


class Solution:
    def get_next_pos(self, pos, board):
        n = len(board)
        row = n-1-(pos-1)//n
        col = (pos-1) % n

        if row % 2 == n % 2:
           col = n - 1 - col

        num = board[row][col]
        return (pos , row, col) if num == -1 else (num, row, col)


    def snakesAndLadders(self, board: List[List[int]]) -> int:
        
        end = len(board) * len(board)
        q = deque() 
        seen = set()  
        q.append((1,0))
        seen.add((len(board)-1,0))

        while q:

            n = len(q)
            
            for _ in range(n):

                pos, step = q.popleft()
                
                if pos == end:
                    return step   
                
                
                for p in range(1, 7):
                    
                    if pos + p > end: break

                    next_pos, row, col = self.get_next_pos(pos + p, board)
                    
                    if next_pos == end:
                        return step + 1    

                    if (row,col) not in seen:

                        q.append((next_pos,step+1))
                        seen.add((row,col))
        return -1


board = [[-1,-1],[-1,-1]]
sol = Solution()
res = sol.snakesAndLadders(board)

print(res)