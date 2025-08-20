from typing import List

class UnionFind:

    def __init__(self, n):
        self.parent = [0] * n
        self.size = [1] * n

        for i in range(n):
            self.parent[i] = i

    def make_set(self, v):

        self.parent[v] = v
        self.size[v] = 1

    def union(self, a, b):

        parent_a = self.find(a)
        parent_b = self.find(b)

        if parent_a != parent_b:
                
                if self.size[parent_b] < self.size[parent_a]: # Union by path's size Rank

                    parent_a, parent_b = parent_b, parent_a # swap elements
            
                self.parent[parent_a] = parent_b # b's a ancestor therefore ancestor of a's descendents 
                self.size[parent_b] += self.size[parent_a]

   
    def find(self, a):

        if a == self.parent[a]:
            return a

        self.parent[a] = self.find(self.parent[a])  # With path compression

        return  self.parent[a]     



class Solution:

    def next_states(self, state, grid, m, n, stack, already): # Push the next state directly into stack
           
        dirs = [(0,1), (0,-1), (-1, 0), (1, 0)]

        for dir in dirs:
            next_state = (dir[0] +  state[0], dir[1] + state[1])

            if  (next_state[0],next_state[1]) not in already and -1 < next_state[0] < m and  -1 < next_state[1] < n and grid[next_state[0]][next_state[1]] == '1':
                stack.append(next_state)


    def dfs(self,grid: List[List[str]], stack:list , already:set):

        while stack:

            curr_state = stack.pop()
            already.add(curr_state)
            self.next_states(curr_state,grid,len(grid),len(grid[0]), stack, already) # Push the next state directly into stack
            

    def numIslandsDFS(self, grid: List[List[str]]) -> int:
        count = 0
        already = set()
        stack = []
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r,c) not in already and grid[r][c] == '1':
                    stack.append((r,c))
                    self.dfs(grid,stack,already)
                    count+=1
        return count
    
    def toIdx(self,col,i,j):
        
        return i * col + j

    def isInside(self,n,m,i,j):    
        
        return  0 <= i < n and  0 <= j < m 

    def numIslands(self, grid: List[List[str]]) -> int:
        
        n, m = len(grid), len(grid[0])
        
        componets = 0
        
        union_find = UnionFind(n*m)
        
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                
                if grid[r][c] == '1':
                    vrt_x = self.toIdx(m, r, c)  
                    componets+=1
                        
                    
                    for nei in [(r+1, c), (r-1, c), (r, c-1), (r, c+1)]:
                        dir_row, dir_col = nei    
                        if self.isInside(n, m, dir_row, dir_col) and grid[dir_row][dir_col] == '1':
                            vrt_y = self.toIdx(m, dir_row, dir_col) 
                            if union_find.find(vrt_x) != union_find.find(vrt_y):
                                union_find.union(vrt_y, vrt_x) 
                                componets-=1
                            
                                                                   
        
        return componets
    


# Expect 2
grid = [["1","1","1","1","1","0","1","1","1","1"],
        ["1","0","1","0","1","1","1","1","1","1"],
        ["0","1","1","1","0","1","1","1","1","1"],
        ["1","1","0","1","1","0","0","0","0","1"],
        ["1","0","1","0","1","0","0","1","0","1"],
        ["1","0","0","1","1","1","0","1","0","0"],
        ["0","0","1","0","0","1","1","1","1","0"],
        ["1","0","1","1","1","0","0","1","1","1"],
        ["1","1","1","1","1","1","1","1","0","1"],
        ["1","0","1","1","1","1","1","1","1","0"]]   

sol = Solution()
res = sol.numIslands(grid)
print(res)