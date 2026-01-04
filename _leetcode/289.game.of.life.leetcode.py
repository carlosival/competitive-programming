from typing import List

class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """

        def neibourghs(board, r, c ,row, col):

            nort = 1 if r-1 > -1 and board[r-1][c] > 0 else 0
            nort_west = 1 if r-1 > -1 and c-1 > -1 and board[r-1][c-1] > 0 else 0
            nort_est = 1 if r-1 > -1 and c+1 < col and board[r-1][c+1] > 0 else 0
            sur = 1 if r+1 < row and board[r+1][c] > 0 else 0
            sur_west = 1 if r+1 < row and c-1 > -1  and board[r+1][c-1] > 0 else 0
            sur_est = 1 if r+1 < row and c+1 < col and board[r+1][c+1] > 0 else 0
            west = 1 if c-1 > -1 and board[r][c-1] > 0 else 0
            est = 1 if c+1 < col and board[r][c+1] > 0 else 0

            sumall = nort + nort_west + nort_est + sur + sur_west + sur_est + west + est

            #rules
            if board[r][c] == 1 and sumall > 3: # Overpopulation
                return 2
            if board[r][c] == 1 and sumall < 2: # Underpopulation
                return 2        
            if board[r][c] == 0 and sumall == 3: # Recover from dead
                return -1

            return board[r][c]

        row = len(board)
        col = len(board[0])

        for r in range(row):
            for c in range(col):
                board[r][c] = neibourghs(board,r,c,row,col)

        for r in range(row):
            for c in range(col):
                if board[r][c] == -1:
                    board[r][c] = 1
                if  board[r][c] == 2:
                    board[r][c] = 0

board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]

sol = Solution()

sol.gameOfLife(board)

print(board)

