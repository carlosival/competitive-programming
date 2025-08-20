from typing import List

class Solution:

    def helperTLE(self, idx, amount, coins,dp)-> int: # TLE
 
        if amount < 0:
            return 0
        if amount == 0:
            return 1

        if dp[idx][amount] !=-1:
            return dp[idx][amount]

        dp[idx][amount] = 0

        for i in range(idx,len(coins)):

            dp[idx][amount]+= self.helperTLE(i, amount-coins[i], coins, dp)        

        return dp[idx][amount]

    def helper(self, idx, amount, coins,dp)-> int:
 
        if amount < 0 or idx >= len(coins):
            return 0
        if amount == 0:
            return 1

        if dp[idx][amount] !=-1:
            return dp[idx][amount]

        dp[idx][amount] = 0

        dp[idx][amount]+= self.helper(idx+1, amount, coins, dp)  
        dp[idx][amount]+= self.helper(idx, amount - coins[idx], coins, dp)      

        return dp[idx][amount]

    def change(self, amount: int, coins: List[int]) -> int:

        dp = [[-1 for _ in range(amount+1)] for _ in range(len(coins))]

        return self.helper(0,amount,coins, dp) 
    
amount = 100
coins = [1,101,102,103]

sol = Solution()

res = sol.change(amount, coins)
print(res)