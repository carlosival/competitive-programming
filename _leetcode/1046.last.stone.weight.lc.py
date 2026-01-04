import heapq
from typing import List

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        for i in range(len(stones)):
            stones[i] = -stones[i]  

        heapq.heapify(stones)
    
        while len(stones) > 1:
            
            stone1 = heapq.heappop(stones)
            stone2 = heapq.heappop(stones)

            new_stone = stone1 - stone2

            if new_stone != 0:
               heapq.heappush(stones, new_stone) 

        return -stones[0] if len(stones) == 1 else 0 



stones = [2,7,4,1,8,1]
sol = Solution()
sol.lastStoneWeight(stones)