from typing import List

class Solution:

    def existhelper(self, board: List[List[str]], word: str, w_idx, curr_state, already:List[List[str]]) -> bool:

        
        if len(word)-1 == w_idx and word[-1] == board[curr_state[0]][curr_state[1]]:
            return True
        
        next_states = []

        if word[w_idx] == board[curr_state[0]][curr_state[1]]:
        
            already[curr_state[0]][curr_state[1]] = True

            #right state
            if curr_state[1]+1 < len(board[0])  and not already[curr_state[0]][curr_state[1]+1]:
                next_states.append((curr_state[0],curr_state[1]+1))

            #left state
            if curr_state[1]-1 > -1  and not already[curr_state[0]][curr_state[1]-1]:
                next_states.append((curr_state[0],curr_state[1]-1))

            #top state
            if curr_state[0]-1 > -1 and  not already[curr_state[0]-1][curr_state[1]]:
                next_states.append((curr_state[0]-1,curr_state[1]))

            #down state
            if curr_state[0]+1 < len(board) and not already[curr_state[0]+1][curr_state[1]]:
                next_states.append((curr_state[0]+1,curr_state[1]))


            for state in next_states:

                already[state[0]][state[1]] = True
                result = self.existhelper(board,word,w_idx+1,state,already)
                if result: return result
                already[state[0]][state[1]] = False

            already[curr_state[0]][curr_state[1]] = False

        return False


    def exist(self, board: List[List[str]], word: str) -> bool:

        row = len(board)
        col = len(board[0])

        already = [[False for _ in range(col)] for _ in range(row)]

        for r in range(row):
            for c in range(col):
                if self.existhelper(board,word, 0,(r,c),already):
                    return True
        
        return False
    

board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
word = "ABCB"

sol = Solution()
res = sol.exist(board, word)
print(res)