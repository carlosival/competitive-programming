from typing import List



# Definition for a QuadTree node.
class Node:
    def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight


class Solution:
    

    def allsame(self, grid: List[List[int]], r_init, col_init, width) -> bool:
        
        for r in range(r_init, r_init + width):
           for c in range(col_init, col_init + width):
               if grid[r][c] != grid[r_init][col_init]:
                   return False
        return  True

    def constructhelper(self,grid: List[List[int]], r_init, col_init, width: int) -> Node:

        if self.allsame(grid,r_init,col_init,width):
            return Node(grid[r_init][col_init], True ,None,None,None, None)
        
        
        
        nodetl = self.constructhelper(grid, r_init, col_init, width//2)
        nodetr = self.constructhelper(grid, r_init, col_init + width//2 , width//2)
        nodebl = self.constructhelper(grid, r_init + width//2, col_init, width//2)
        nodebr = self.constructhelper(grid, r_init + width//2, col_init + width//2, width//2)

        
        return Node( 1, False,  nodetl , nodetr , nodebl, nodebr)


    def construct(self, grid: List[List[int]]) -> Node:
        
        n = len(grid)

        return self.constructhelper(grid,0,0,n)
    

grid1 = [[1,1,1,1,0,0,0,0],[1,1,1,1,0,0,0,0],[1,1,1,1,1,1,1,1],[1,1,1,1,1,1,1,1],[1,1,1,1,0,0,0,0],[1,1,1,1,0,0,0,0],[1,1,1,1,0,0,0,0],[1,1,1,1,0,0,0,0]]
grid = [[0,1],[1,0]]
sol = Solution()
res = sol.construct(grid)