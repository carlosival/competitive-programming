from typing import List
import math

DAY = 0
TRX = 1
STCK = 2
PRFT = 3

class Stack:
    def __init__(self):
        self.stack = set()
        self.top = -math.inf
    
    def insert(self, action):
        
        if not self.validate(action, 2):
           return 

        if self.top < action[PRFT]:    
           self.top = action[PRFT]
        
        self.stack.add(action)
         

    def validate(self, action, k = 2): 
        if action[TRX] > k:
            return False

        return True      


class Solution:
    def maxProfitPaper(self, prices: List[int]) -> int:


        T_i10 = 0
        T_i11 = -math.inf

        for price in prices:
            T_i10 = max(T_i10, T_i11 + price)
            T_i11 = max(T_i11, -price)
          

        return T_i10

    def maxProfitTLE(self, prices: List[int]) -> int:

        def generate_actions(day,action,price):

            if day < 0:
                raise ValueError("Invalid value")

            if day == 0:

                return [(0,0,0,0),(0,1,1,-prices[0])]

            if action[STCK] == 0: 
                return [(day,action[TRX],action[STCK],action[PRFT]),(day,action[TRX]+1,1,action[PRFT]-price)]

            return [(day,action[TRX]+1,0,action[PRFT]+price),(day,action[TRX],action[STCK],action[PRFT])]
        

        max_profit_no_stock = 0
        max_profit_stock = -prices[0]
        
        prev_no_stock = None 
        prev_stock = None  
        new_no_stock = None   
        new_stock = None

        for idx, price in enumerate(prices):
            
            if prev_no_stock == None and prev_stock == None:
        
               new_no_stock = Stack()
               new_stock = Stack()
               new_no_stock.insert((0,0,0,0))
               new_stock.insert((0,1,1,-price))
            else:
                
                new_no_stock = Stack()
                new_stock = Stack()

                for act in prev_no_stock.stack:

                    next_action_day = generate_actions(idx,act,price)
                    new_no_stock.insert(next_action_day[0])
                    new_stock.insert(next_action_day[1])

                for act in prev_stock.stack:

                    next_action_day = generate_actions(idx,act,price)
                    new_no_stock.insert(next_action_day[0])
                    new_stock.insert(next_action_day[1])    

            max_profit_no_stock = max(max_profit_no_stock, new_no_stock.top)
            max_profit_stock = max(max_profit_stock,new_stock.top)

            prev_no_stock = new_no_stock
            prev_stock = new_stock

                    
        return max_profit_no_stock
          
    def maxProfitOld(self, prices: List[int]) -> int:

        k = 2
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
                    
        return dp[days-1][k-1][0] if k < days/2 else dp[days-1][days-1][0]

    def maxProfit(self, prices: List[int]) -> int:

        SELL = 0
        BUY = 1
        K = 1

        profits = [ [ [0,0] for _ in range(len(prices))]  for _ in range(2)]
        
        profits[SELL][0][0] = -math.inf
        profits[BUY][0][0] = 0 - prices[0]


        for day in range(1,len(prices)):

            # maxProfit by selling or not in i day
            if  profits[BUY][day-1][0] + prices[day] > profits[SELL][day-1][0]: # If sell is the max option:

                profits[SELL][day][0] =  profits[BUY][day-1][0] + prices[day]
                profits[SELL][day][1] += 1
   
            else:    
                profits[SELL][day] = profits[SELL][day-1]


            # maxProfit by buying or not in i day

            if  profits[SELL][day-1][1] < K and profits[SELL][day-1][0] - prices[day] > profits[BUY][day-1][0]:
              profits[BUY][day] = profits[SELL][day-1][0] - prices[day]
            else:
                profits[BUY][day] = profits[BUY][day-1]    

        return  profits[SELL][-1][0]  if  profits[SELL][-1][0] > 0 else 0


sol = Solution()
prices1 = [1]
prices  = [7,1,5,3,6,4]
res = sol.maxProfit(prices)
print(res)