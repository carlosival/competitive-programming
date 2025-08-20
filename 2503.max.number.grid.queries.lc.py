from typing import List
import heapq

class Solution:

    def outBounds(self,spot,grid):
        r, c= spot
        r_limit = len(grid)
        c_limit = len(grid[0])
        
        return   r < 0 or r >= r_limit or  c < 0 or c >= c_limit

    def dfsTLS(self,spot,treshold,grid, already)-> int:

        if self.outBounds(spot, grid): return 0

        if grid[spot[0]][spot[1]] >= treshold: return 0

        val = 1
        already.add(spot)
        
        for dir in [(-1,0),(1,0),(0,1),(0,-1)]:
            new_spot = dir[0] + spot[0] , dir[1] + spot[1]
                
            if new_spot not in already:
                val+= self.dfs(new_spot,treshold,grid, already)    

        return val


    def maxPointsTLS(self, grid: List[List[int]], queries: List[int]) -> List[int]:
        n = len(queries)
        answer =  [0] * n
        for i in range(n):

            answer[i] = self.dfs((0,0),queries[i], grid,set())

        return answer
    
    def maxPoints(self, grid: List[List[int]], queries: List[int]) -> List[int]:
        
        n = len(queries)
        answer =  [0] * n
        
        for i, q in enumerate(queries):
            queries[i] = q,i
        
        heap = []
        
        queries.sort(key= lambda x: x[0])
        
        expansion = 0
        
        col = len(grid[0])
        row = len(grid)
        already = [[False for _ in range(col)] for _ in range(row)]
        heapq.heappush(heap, (grid[0][0],(0,0)))
        already[0][0] = True
        
        for i in range(n):

            while heap and heap[0][0] < queries[i][0]:

                expansion+=1

                _ , spot = heapq.heappop(heap)

                already[spot[0]][spot[1]] = True

                for dir in [(-1,0),(1,0),(0,1),(0,-1)]:
                    new_spot = dir[0] + spot[0] , dir[1] + spot[1]
                    if not self.outBounds(new_spot, grid) and not already[new_spot[0]][new_spot[1]]:
                        heapq.heappush(heap, (grid[new_spot[0]][new_spot[1]], new_spot))
                        already[new_spot[0]][new_spot[1]] = True
            answer[queries[i][1]] = expansion

        return answer

grid = [[1,2,3],[2,5,7],[3,5,1]]
queries = [5,6,2]

sol = Solution()

res = sol.maxPoints(grid, queries)

print(res)