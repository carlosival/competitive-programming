from typing import List
from queue import PriorityQueue

class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:

        rooms = [0] * n
        pq = PriorityQueue(n)
        pq_not_use = PriorityQueue(n)

        for i in range(n):
            pq_not_use.put(i)

        meetings.sort(key=lambda x: x[0])

        for meeting in meetings:

            while not pq.empty() and pq.queue[0][0] <= meeting[0]:
                    _, room = pq.get()
                    pq_not_use.put(room)
            
            if not pq_not_use.empty():
                
                room = pq_not_use.get()
                pq.put((meeting[1], room))
                rooms[room]+=1
            else:
                end, room = pq.get()
                pq.put((meeting[1] - meeting[0] + end, room))
                rooms[room]+=1 
                



        return max(range(len(rooms)), key=lambda i: rooms[i])

n = 4
meetings = [[48,49],[22,30],[13,31],[31,46],[37,46],[32,36],[25,36],[49,50],[24,34],[6,41]]

sol = Solution().mostBooked(n, meetings)

print(sol)