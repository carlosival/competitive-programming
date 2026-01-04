from typing import List

class Solution:

    def binary_search(self,intervals,target,l,r):
            
            if l > r:
                 return -1
            
            left = l
            right = r

            while left < right:

                mid = (right - left)//2 + left

                if intervals[mid][0] >= target[1]:
                    right = mid
                else:
                    left = mid + 1


            if intervals[left][0] >= target[1]:
                return  intervals[left][2]
            return -1  



    def findRightInterval(self, intervals: List[List[int]]) -> List[int]:
        n = len(intervals)
        out = [-1] * n   
        interv_mod = [[ intervals[i][0], intervals[i][1], i] for i in range(n)]

        interv_mod.sort(key = lambda x: x[0])

        for i in range(n):

            out[interv_mod[i][2]] = self.binary_search(interv_mod, interv_mod[i],i+1,n-1)

        return out


intervals = [[1,1],[3,4]]

sol = Solution().findRightInterval(intervals)
print(sol)