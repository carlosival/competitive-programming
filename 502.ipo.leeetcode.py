
from queue import PriorityQueue
from typing import List

class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:

        curr_capital = w
        min_capital = PriorityQueue()
        max_profit = PriorityQueue()

        n = len(capital)

        for i in range(n):
            min_capital.put((capital[i],profits[i]))

        while k > 0:
            
            while not min_capital.empty() and curr_capital >= min_capital.queue[0][0]:

                _, profit  = min_capital.get()
                max_profit.put((-profit,profit))

            if not max_profit.empty():

                _, profit  = max_profit.get()
                curr_capital += profit

            k-=1

        return curr_capital

k = 2
w = 0 
profits = [1,2,3] 
capital = [0,1,1]

sol = Solution()
res = sol.findMaximizedCapital(k,w,profits=profits,capital=capital)