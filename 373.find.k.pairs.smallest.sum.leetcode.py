from typing import List
import heapq
from queue import PriorityQueue

class Solution:
    def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
        n = len(nums1)
        m = len(nums2)
        already = set()
        pairs = []
        pq = PriorityQueue()
        pq.put((nums1[0] + nums2[0],(0,0)))    
        already.add((0,0))
        while not pq.empty():

            _, pair  = pq.get()
            pairs.append((nums1[pair[0]], nums2[pair[1]]))
            if len(pairs) == k: return pairs

            par1 = (pair[0]+1,pair[1])
            par2 = (pair[0],pair[1]+1)
            par3 = (pair[0]+1,pair[1]+1)
        
            if par1 not in already and par1[0] < n:
                pq.put((nums1[par1[0]] + nums2[par1[1]], par1))
                already.add(par1)
            if par2 not in already and par2[1] < m:
                pq.put((nums1[par2[0]] + nums2[par2[1]], par2)) 
                already.add(par2) 

            if par3 not in already and par3[0] < n and par3[1] < m:
                pq.put((nums1[par3[0]] + nums2[par3[1]], par3))
                already.add(par3)   
        return pairs


    def kSmallestPairsEstudiar(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
        res = []
        queue = [(nums1[0] + nums2[0], 0, 0)]
        # for idx, num in enumerate(nums1):
        #     heappush(queue, ( nums1[idx] + nums2[0], idx, 0))
        for _ in range(k):
            # print(queue)
            _, idx1, idx2 = heappop(queue)
            res.append([nums1[idx1], nums2[idx2]])
            if idx2 == 0 and idx1 + 1 < len(nums1):
                heappush(queue, (nums1[idx1+1] + nums2[0], idx1 + 1, 0))

            if idx2 + 1 < len(nums2):
                heappush(queue, (nums1[idx1] + nums2[idx2 + 1], idx1, idx2 + 1))
        return res

nums1 = [1,7,11]
nums2 = [2,4,6]
k = 3

sol = Solution()
res = sol.kSmallestPairs(nums1,nums2,k)
print(res)