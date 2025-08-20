from typing import List

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        # zip by position     
        sort_pos = sorted(zip(position, speed), key=lambda x: x[0])
        monostack = []

        n = len(position)

        for i in range(n):
            
            steps = float((target - sort_pos[i][0]) /sort_pos[i][1])
            while len(monostack) > 0 and monostack[-1] <= steps:
                monostack.pop()

            monostack.append(steps)

        return len(monostack)
    
target = 10
position = [0,4,2] 
speed = [2,1,3]

sol = Solution()

sol.carFleet(target,position,speed)
