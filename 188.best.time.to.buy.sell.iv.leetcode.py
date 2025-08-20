from typing import List

class Solution:

    def helper(self, day, prices, state, tranx, k, dp) -> int:

        if day >= len(prices) or tranx >= k:
            return 0

        if dp[day][tranx][state] > -1:
            return dp[day][tranx][state]

        if state == 0:

            buy = - prices[day] + self.helper(day+1,prices, 1, tranx,k,dp)

            do_nothing = self.helper(day+1,prices, 0, tranx,k,dp)

            dp[day][tranx][state] = max(buy, do_nothing)
            
        else:

            sell = prices[day] + self.helper(day+1 ,prices, 0, tranx+1, k, dp)

            do_nothing = self.helper(day+1 , prices, 1, tranx,k, dp )

            dp[day][tranx][state] = max(sell, do_nothing)
        
        
        return dp[day][tranx][state]


    def maxProfit(self, k: int, prices: List[int]) -> int:
        tranx = k
        days = len(prices)
        dp = [ [ [ -1 for _ in range(2)] for _ in range(tranx + 1)] for _ in range(days)] # dp[days][tranx][state]

        return self.helper(0,prices, 0, 0,k, dp)
                

sol = Solution()
k = 11
prices = [48,12,60,93,97,42,25,64,17,56,85,93,9,48,52,42,58,85,81,84,69,36,1,54,23,15,72,15,11,94]
k1 = 2
prices1 = [3,2,6,5,0,3]
res = sol.maxProfit(k1,prices1)
print(res)