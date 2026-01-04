from typing import List
import heapq
import math

class Solution:

      def dfs(self, amount, coins, dp):

            if amount == 0:
                  return 0

            if amount in dp:
                  return dp[amount]

            res = math.inf     

            for coin in coins:

                  if coin <= amount:
                     res = min(res, 1 +  self.dfs(amount-coins, coins , dp))

            
            dp[amount] = res

            return dp[amount]      


      def coinChange(self, coins: List[int], amount: int) -> int:

            
            res = self.dfs(amount, coins , {})

            return -1 if res < math.inf else res

      def coinChangeTL(self, coins: List[int], amount: int) -> int:
            
            if amount == 0:
                  return -1
          
            already = [False] * amount
            heap = []  
            for coin in coins:
                if coin <= amount:
                  heapq.heappush(heap,(1, amount-coin))


            while heap:
                  step , new_amount = heapq.heappop(heap)

                  if new_amount == 0:
                        return step
                  
                  already[new_amount] = True

                  for coin in coins:
                        if coin <= new_amount and not already[new_amount-coin]:
                              heapq.heappush(heap,(step+1, new_amount-coin)) 

            return -1      
    

coins = [1,2,5]
amount = 11



sol = Solution()
res = sol.coinChange(coins, amount)

print(res)