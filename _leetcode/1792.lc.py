import heapq
from typing import List

class Solution:
    def maxAverageRatio(self, classes: List[List[int]], extraStudents: int) -> float:

        heap = []
        suma = 0
        n = len(classes)
        for c in classes:
            a = c[0]
            b = c[1]
            next_incr = a / b - (a + 1) / (b + 1)
            heapq.heappush( heap ,(next_incr,(a,b)))

        while extraStudents > 0:
            
            _, ratio = heapq.heappop(heap)
            a, b = ratio
            a+=1
            b+=1
            next_incr = a / b - (a + 1) / (b + 1)
            heapq.heappush( heap ,(next_incr,(a,b)))
            extraStudents-=1
        
        while heap:

            _, ratio = heapq.heappop(heap)
            a, b = ratio
            suma+= (a/b)
        
        return suma / n
    
classes = [[1,2],[3,5],[2,2]]
extraStudents = 2

res = Solution().maxAverageRatio(classes,extraStudents)
print(res)