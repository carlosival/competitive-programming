
from queue import PriorityQueue
import math
from typing import List
class Solution:
    def maxKelements(self, nums: List[int], k: int) -> int:

        # init priority queue

        # Create a priority queue
        pq = PriorityQueue()
        n = len(nums)

        #prepared priority queue
        for idx in range(n):
            pq.put((nums[idx] *-1, idx))

        op = k
        suma = 0
        
        while  not pq.empty() and op > 0:

            op-=1
            val, idx = pq.get()
            val*=-1
            suma+=val
            new_val = math.ceil(val/3) * -1
            if new_val != 0:
                pq.put((new_val, idx))

        return suma

nums = [10,10,10,10,10]
k = 5

sol = Solution()

res = sol.maxKelements(nums, k)
print(res)

