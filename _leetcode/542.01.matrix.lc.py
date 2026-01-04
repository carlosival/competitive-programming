from typing import List

class Solution:

    def bfs(self, queue, res ,visit, rows, cols):
        idx = 0
        n = len(queue)
        while idx < n:

            i, j = queue[idx]

            for r, c in [(-1,0),(1,0),(0,-1),(0,1)]:
                n_i = i + r
                n_j = j + c
                if  -1 < n_i < rows and  -1 < n_j < cols and (n_i, n_j) not in visit:
                    res[n_i][n_j] = res[i][j] + 1
                    visit.add((n_i, n_j))
                    queue.append((n_i,n_j))
                    n+=1

            idx+= 1 

        return res

    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:

        rows = len(mat)
        cols = len(mat[0])
        queue = []
        res = [ [0 for _ in range(cols)] for _ in range(rows)]
        visit = set()
        for row in range(rows):
            for col in range(cols):

                if mat[row][col] == 0:

                    queue.append((row, col)) 
                    visit.add((row, col))


        return self.bfs(queue, res, visit, rows, cols)
    

mat = [[0,0,0],[0,1,0],[0,0,0]]

res = Solution().updateMatrix(mat)