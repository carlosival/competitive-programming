
from typing import List

class Solution:
    def partitionLabels(self, s: str) -> List[int]:

        mapChar = {}
        start = []
        res = []
        
        for i in range(len(s)):

            if s[i] in mapChar:

                while start[-1] > mapChar[s[i]]:

                    start.pop()
            else:
                mapChar[s[i]] = i    
                start.append(i)        

        start.append(len(s))

        for i in range(1, len(start)):

            res.append(start[i] - start[i-1])


        return res
    
s = "eccbbbbdec"

sol = Solution()
res = sol.partitionLabels(s)
print(res)