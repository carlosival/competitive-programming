import heapq
from typing import List
from collections import defaultdict

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:

    
        graph = defaultdict(list)
        path = []
        for ticket in tickets:

            to_i = (ord(ticket[1][0]) - ord('A')) * 26**2 + (ord(ticket[1][1])- ord('A')) * 26**1 + (ord(ticket[1][2]) - ord('A')) * 26**0
            heapq.heappush( graph[ticket[0]], (to_i , ticket[1]))  

        
        path = []
        stack = ["JFK"]

        while stack:

            curr = stack[-1]

            if not graph[curr]: 
                path.append(stack.pop())
            else:
                stack.append(heapq.heappop(graph[curr])[1])    

        return path[::-1] # Return reverse Path
    
tickets=[["JFK","KUL"],["JFK","NRT"],["NRT","JFK"]]

sol = Solution().findItinerary(tickets)