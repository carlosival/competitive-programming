import math
from typing import List

class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:

        if k >= len(prices) >> 1: # case where k is infinite don't matter
            in_hand = 2
            days = len(prices)

            dp = [[-math.inf for _ in range(in_hand)] for _ in range(days+1)] 

            dp[0][0] = 0
            dp[-1][0] = 0
            dp[0][1] = -prices[0]
            
                    
            for day, price in enumerate(prices):
                    dp[day][1] = max(dp[day-1][1], dp[day-1][0] - price)   
                    dp[day][0] = max(dp[day-1][0], dp[day-1][1] + price)
                    
                        
            return dp[days-1][0] 

        else:

            in_hand = 2
            days = len(prices)

            dp = [[[-math.inf for _ in range(in_hand)] for _ in range(k)] for _ in range(days+1)] 

            dp[0][0][0] = 0
            dp[-1][0][0] = 0
            dp[0][0][1] = -prices[0]
            
            def tranx_before(day,price,trnx,stock,dp):
                
                # transation of buying there is to cases is first tranx or it is a sequence transacion
                if stock == 1:
                    if trnx == 0:
                        return -price
                    else:
                        return dp[day-1][trnx-1][0] - price

                if stock == 0: # You have to complete a previuos initiated transation
                    return dp[day-1][trnx][1] + price
                    
            
            for day, price in enumerate(prices):   
                for trnx in range(k):
                    dp[day][trnx][0] = max(dp[day-1][trnx][0], tranx_before(day,price,trnx,0,dp))
                    dp[day][trnx][1] = max(dp[day-1][trnx][1], tranx_before(day,price,trnx,1,dp))
                        
            return dp[days-1][k-1][0] 
                


sol = Solution()
k = 11
prices = [48,12,60,93,97,42,25,64,17,56,85,93,9,48,52,42,58,85,81,84,69,36,1,54,23,15,72,15,11,94]
res = sol.maxProfit(k,prices)
print(res)