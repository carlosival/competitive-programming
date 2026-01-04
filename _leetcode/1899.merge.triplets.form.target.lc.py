from typing import List


class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:

        pass_first_criteria = list(filter(lambda x: x[0] <= target[0] and x[1] <= target[1] and x[2] <= target[2] , triplets))

        equal1 = list(filter(lambda x: x[0] == target[0], pass_first_criteria))
        equal2 = list(filter(lambda x: x[1] == target[1], pass_first_criteria))
        equal3 = list(filter(lambda x: x[2] == target[2], pass_first_criteria))

        return len(equal1) > 0 and len(equal2) > 0 and len(equal3) > 0
    


triplets = [[1,2,3],[7,1,1]]
target = [7,2,3]


sol = Solution()
res = sol.mergeTriplets(triplets, target)

print(res)