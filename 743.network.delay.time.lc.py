from queue import PriorityQueue
from typing import List

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        pq = PriorityQueue()
        dist = [-1] * (n+1)
        cnt_uknow = n
        maxi = -1
        graph = [[] for _ in range(n+1)]
        
        for time in times:
            
            graph[time[0]].append((time[1], time[2]))
            
            
        pq.put((0, k ))
        
        
        while not pq.empty():

            time, node = pq.get()

            if dist[node] == -1:    
                dist[node] = time
                cnt_uknow -= 1
                maxi = max(maxi,dist[node])


                for next_node, next_time in graph[node]:
    
                    if dist[next_node] == -1:
                        pq.put(( time + next_time,  next_node))
                            
        

        return maxi if cnt_uknow == 0 else -1
    
times=[[1,2,1],[2,3,1],[1,4,4],[3,4,1]]
n=4
k=1

res = Solution().networkDelayTime(times,n,k)