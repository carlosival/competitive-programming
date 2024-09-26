import math
from typing import List


class Solution:
    def maxProfitPayper(self, prices: List[int]) -> int:

        profit_ik0 = 0
        profit_ik1 = -math.inf
   
        for price in prices:
            profit_ik0_old = profit_ik0
            profit_ik0 = max( profit_ik0, profit_ik1  + price)
            profit_ik1 = max( profit_ik1, profit_ik0_old - price)


        return profit_ik0

    def maxProfit(self, prices: List[int]) -> int:

        profit = [[0 for x in range(len(prices)+1)] for y in range(2)]

        profit[0][0] = 0
        profit[1][0]= -math.inf
   
        for i, price in enumerate(prices, start=1):
            
            profit[0][i] = max( profit[0][i-1], profit[1][i-1]  + price)
            profit[1][i] = max( profit[1][i-1], profit[0][i-1] - price)


        return profit[0][len(prices)]    


sol = Solution()
prices = prices = [7,1,5,3,6,4]
res = sol.maxProfit(prices)
print(res)