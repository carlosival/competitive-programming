from typing import List
from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        timer = 0
        map_frec = Counter(tasks)
        heap = [-frec for frec in map_frec.values()]
        dq = deque()
        heapq.heapify(heap)

        while heap or dq:

            timer+=1

            if heap:
                val = heapq.heappop(heap) + 1
                if val != 0:   
                    dq.append((val, timer + n ))

            while dq and dq[0][1] == timer:
                   heapq.heappush(heap, dq.popleft()[0]) 
    

        return timer 
    

tasks = ["A","A","A","B","B","B"]
n = 2

sol = Solution()

res = sol.leastInterval(tasks,n)
print(res)