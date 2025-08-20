from typing import List

class Solution:

    def dfs(self,i,q,dp):

        if i >= len(q): return 0

        if dp[i] > 0: return dp[i] 

        dp[i] = q[i][0]

        for o in range(i + q[i][1] + 1, len(q)):
            dp[i] = max(dp[i],self.dfs(i+1,q,dp), q[i][0] + self.dfs(o,q,dp))

        return dp[i]    

    def mostPoints(self, questions: List[List[int]]) -> int:
        
        dp = [0] * len(questions)
        
        return self.dfs(0,questions,dp)
    
arr = questions = [[3,2],[4,3],[4,4],[2,5]]
sol = Solution()

res = sol.mostPoints(arr)

print(res)

    

