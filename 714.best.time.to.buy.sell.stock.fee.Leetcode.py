import math
from typing import List


class Solution:
    
    def maxProfit(self, prices: List[int], fee: int) -> int:

        profit = [[0 for x in range(len(prices)+1)] for y in range(2)]

        profit[0][0] = 0
        profit[1][0]= -math.inf
   
        for i, price in enumerate(prices, start=1):
            
            profit[0][i] = max( profit[0][i-1], profit[1][i-1]  + price)
            profit[1][i] = max( profit[1][i-1], profit[0][i-1] - price - fee)


        return profit[0][len(prices)]    


sol = Solution()
prices = [1,3,2,8,4,9] 
fee = 2
res = sol.maxProfit(prices,fee)
print(res)