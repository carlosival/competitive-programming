from typing import List
class Solution:
    
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        n = len(gas)
        deficit = 0
        curr_sum = 0
        idx = 0
        for i in range(n):

            curr_sum += gas[i] - cost[i]

            if curr_sum < 0:
                deficit += curr_sum
                curr_sum = 0   
                idx = i+1
               
            

        # check if we have enough to compesate

        return idx if curr_sum  >= -deficit else -1









gas = [2,3,4]
cost = [3,4,3]

sol = Solution()

res = sol.canCompleteCircuit(gas, cost)
print(res)