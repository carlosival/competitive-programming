from typing import List

class Solution:
    def hIndex(self, citations: List[int]) -> int:

        sorted_desc = sorted(citations, reverse=True)

        idx = 0
        num = sorted_desc[idx]

        while idx < len(sorted_desc) and num >= idx+1:
            idx+=1
            if idx < len(sorted_desc):
                num = sorted_desc[idx]

        return idx    
    

citations = [100,40,30,20,3]
sol = Solution()
res = sol.hIndex(citations)   
print(res) 