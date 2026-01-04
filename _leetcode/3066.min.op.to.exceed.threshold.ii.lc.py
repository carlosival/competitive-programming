import heapq
from typing import List

class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:

        heapq.heapify(nums)
        cnt = 0
        while nums[0] < k:

            first = heapq.heappop(nums)
            second = heapq.heappop(nums)
            heapq.heappush(nums, first*2 + second)
            cnt+=1

        return cnt    

nums = [2,11,10,1,3]
k = 10

sol = Solution()

res = sol.minOperations(nums, k)
print(res)