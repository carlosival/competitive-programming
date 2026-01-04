from typing import List

class Solution:


    def solveNQueenHelper(self,r,n,board,picks,res):

        
        def place(square,board):
                    
            affect_squares = [square]
            board[square[0]][square[1]] = None    
            # Mark row
            for c in range(n):
                if board[square[0]][c]:
                    board[square[0]][c] = False
                    affect_squares.append((square[0],c))
            
            # Mark col
            for row in range(n):
                if board[row][square[1]]:
                    board[row][square[1]] = False
                    affect_squares.append((row,square[1]))
            
            # Mark dig up right
            
            c = square[1]
            for row in range(square[0],-1,-1):
                if -1 < row < n and -1 < c < n and  board[row][c]:
                    board[row][c] = False
                    affect_squares.append((row,c))
                c+=1


            # Mark dig up left
            c = square[1]
            for row in range(square[0],-1,-1):
                if -1 < row < n and -1 < c < n and  board[row][c]:
                    board[row][c] = False
                    affect_squares.append((row,c))
                c-=1


            # Mark dig down right
            c = square[1]
            for row in range(square[0], n):
                if -1 < row < n and -1 < c < n and  board[row][c]:
                    board[row][c] = False
                    affect_squares.append((row,c))
                c+=1

            # Mark dig down left
            c = square[1]
            for row in range(square[0], n):
                if -1 < row < n and -1 < c < n and  board[row][c]:
                    board[row][c] = False
                    affect_squares.append((row,c))
                c-=1
            

            return affect_squares

        def unplace(board,affectd):
            for square in  affectd:
                board[square[0]][square[1]] = True   

        
        if len(picks) == n:
            view = []
            print(board)
            for r in board:
                stri=""
                for c in r:
                    if c == None:
                        stri+="Q"
                    else:
                        stri+="."
                view.append(stri)

            res.append(view)
            return
        
        for c in range(n):
                if board[r][c]:
                    affect = place((r,c),board)
                    picks.append((r,c))       
                    self.solveNQueenHelper(r+1,n,board,picks,res)
                    picks.pop()
                    unplace(board, affect)





    def solveNQueens(self, n: int) -> List[List[str]]:

        grid = [ [ True for _ in range(n)]  for _ in range(n) ]
        picks = []
        res = []
        

        self.solveNQueenHelper(0,n,grid,picks,res)

        return res


n = 4
sol = Solution()
res = sol.solveNQueens(n)
print(res)