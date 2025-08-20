
#Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end

import heapq
from typing import List


class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        active = 0
        heap = []
        max_overlap = 1
        
        for interval in intervals:

            heapq.heappush(heap,(interval.start,1))
            heapq.heappush(heap,(interval.end,-1))


        while heap:

            _, type = heapq.heappop(heap)

            if type == 1:
                
                active+=1
            else:
                active -= 1    

            max_overlap = max(max_overlap,active)    

        return max_overlap


intervals = [Interval(1,5),Interval(2,6),Interval(3,7),Interval(4,8),Interval(5,9)]

sol = Solution()
res = sol.minMeetingRooms(intervals)
print(res)
