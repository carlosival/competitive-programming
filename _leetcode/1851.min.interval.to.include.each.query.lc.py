
from typing import List
import heapq

class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:

        # Prepared events
        events = []

        for i in range(len(intervals)):
            size = intervals[i][1] - intervals[i][0] + 1
            events.append((intervals[i][0],0,size,i)) # Start event
            events.append((intervals[i][1],2,size,i)) # End event

        for i in range(len(queries)):
            
            events.append((queries[i],1,0,i)) # query event
            
        # Sort Events
        events.sort(key=lambda x: (x[0], x[1]))


        res = [-1] * len(queries)
        active = [False] * len(intervals)

        heap = []

        # Process Event

        for event in events:

            time, typ, size, idx = event

            if typ == 0:

                active[idx] = True
                heapq.heappush(heap,(size,idx))
            
            elif typ == 2:

                active[idx] = False
            
            else:

                while heap and not active[heap[0][1]]:
                    heapq.heappop(heap)

                if heap:

                    res[idx] = heap[0][0]   

        return res
    

intervals1 = [[1,4],[2,4],[3,6],[4,4]]
queries1 = [2,3,4,5]

intervals = [[2,3],[2,5],[1,8],[20,25]]
queries = [2,19,5,22]

sol = Solution()
res = sol.minInterval(intervals, queries)

print(res)

