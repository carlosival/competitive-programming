from typing import List

class Solution:
    def countDays(self, days: int, meetings: List[List[int]]) -> int:

        meetings.sort(key=lambda x: (x[0],x[1]))

        merge_interval = []
        
        # Merge overlaps intervals
        start = meetings[0][0]
        end = meetings[0][1]
        
        for i in range(len(meetings)):

            if meetings[i][0] <= end: # overlaps:
                if meetings[i][1] >= end:
                    end = meetings[i][1]
            else:
                merge_interval.append([start,end])

                start = meetings[i][0]
                end = meetings[i][1]

        merge_interval.append([start,end])

        # discount meetings
        count = days
        for interval in merge_interval:
            count -= (interval[1] - interval[0] + 1)

        return count 
    

days = 57

meetings = [[3,49],[23,44],[21,56],[26,55],[23,52],[2,9],[1,48],[3,31]]

sol = Solution()

res = sol.countDays(days, meetings)

print(res)