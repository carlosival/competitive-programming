from typing import List
from queue import PriorityQueue
from bisect import bisect_right
class Solution:

    """
    DP + Binary Search Solution
    """    
    def jobSchedulingDP(self, startTime, endTime, profit):
        
        jobs = sorted(zip(startTime, endTime, profit), key=lambda x: x[1])
        n = len(jobs)
        
        ends = [jobs[i][1] for i in range(n)]
        dp = [0] * n
        
        for i in range(n):
                s, e, p = jobs[i]
                
                # profit if we take this job
                take = p
                idx = bisect_right(ends, s) - 1
                if idx >= 0:
                        take += dp[idx]
                
                # profit if we skip
                skip = dp[i-1] if i > 0 else 0
                
                dp[i] = max(take, skip)
        
        return dp[-1]    

    """
    Two Heap Solution
    """     

    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:


            pq_ended = PriorityQueue()
            pq_on_use = PriorityQueue()
            tasks = []
            
            for i in range(len(profit)):
                    tasks.append( (startTime[i], endTime[i], profit[i]))

            tasks.sort(key = lambda x: x[0])

            for start,  end, profit in tasks:
                  
                while not pq_on_use.empty() and pq_on_use.queue[0][0] <= start:
                        _, profit_on_use  =   pq_on_use.get()
                        pq_ended.put(-profit_on_use)

                if  pq_ended.empty():
                      pq_on_use.put((end, profit))

                else:
                    profit_end = pq_ended.queue[0]

                    pq_on_use.put( (end, -profit_end + profit))

            while not pq_on_use.empty():
                    _, profit_on_use  =  pq_on_use.get()
                    pq_ended.put(-profit_on_use)

            return -pq_ended.queue[0]


startTime = [1,2,3,3]
endTime = [3,4,5,6]
profit = [50,10,40,70]

sol = Solution().jobSchedulingDP(startTime, endTime, profit)
            
                  


