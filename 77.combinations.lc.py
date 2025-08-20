from typing import List

class Solution:
    def combinehelper(self, n: int, k: int, picks,res,idx):

        if len(picks) == k:
            res.append(picks.copy())
            return
        
        if idx > n:
            return 

        self.combinehelper(n,k,picks,res,idx+1)

        picks.append(idx)
        self.combinehelper(n,k,picks,res,idx+1)
        picks.pop()    
                
                

    def combine(self, n: int, k: int) -> List[List[int]]:

        picks = []
        res = []

        self.combinehelper(n,k,picks,res,1)
        return res


n = 4
k = 2

sol = Solution()
sol.combine(n,k)