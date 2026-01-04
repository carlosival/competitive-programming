from typing import List


class Node:

    def __init__(self):
        self.keys = {}
        self.isWord = False

class Trie:
    def __init__(self):
        self.root = Node()

    def isWord(self):
        return self.root.isWord

    def addWord(self, wrd:str):
        curr = self.root    
        for char in wrd:
            if char not in curr.keys:
               curr.keys[char] = Node() 

            curr = curr.keys[char]

        curr.isWord = True

class Solution:

    def __init__(self):
        self.trie = Trie()

    def dfs(self, state, trie: Node ,board, path, res):
        
        tmp = board[state[0]][state[1]]
        path+= board[state[0]][state[1]]
        nxt_node = trie.keys[board[state[0]][state[1]]]
        board[state[0]][state[1]] = '#'
        
        if nxt_node.isWord:
            res.append(path)
            nxt_node.isWord = False    

        for dir in [(0,1),(0,-1),(1,0),(-1,0)]:

            nxt_state = (state[0] + dir[0],state[1] + dir[1])

            if -1< nxt_state[0]< len(board) and -1 < nxt_state[1]< len(board[0]) and board[nxt_state[0]][nxt_state[1]] != '#' and board[nxt_state[0]][nxt_state[1]] in nxt_node.keys:
                self.dfs(nxt_state, nxt_node, board, path, res)

        board[state[0]][state[1]] = tmp


    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        
        res = []
        
        for wrd in words:
            self.trie.addWord(wrd)  
        
        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] in self.trie.root.keys:
                    curr = self.trie.root
                    self.dfs((r,c),curr,board,"",res)  
        
        return res
    

board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
words = ["oath","pea","eat","rain","hklf", "hf"]

sol = Solution()
res = sol.findWords(board, words)
