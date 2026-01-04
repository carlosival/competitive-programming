from typing import List
import math
class Solution:
    
    def isValid(self, i, arr):
        return i < len(arr) 

    def dfs(self, pos,arr,dp):

        i, j = pos

        if not self.isValid(i, arr):
            return 0

        if dp[i][j] != math.inf:
            return dp[i][j]

        dp[i][j] = arr[i][j] + min(self.dfs((i+1,j),arr,dp),self.dfs((i+1,j+1),arr,dp))

        return dp[i][j]

        


    def minimumTotal(self, triangle: List[List[int]]) -> int:

        dp = []

        for arr in triangle:
            dp.append([])
            for _ in arr:
                dp[-1].append(math.inf)
        
        return self.dfs( (0,0), triangle, dp)


triangle = [[-1],[2,3],[1,-1,-3]]

sol = Solution()

res = sol.minimumTotal(triangle)

print(res)