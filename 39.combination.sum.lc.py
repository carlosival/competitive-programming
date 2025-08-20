from typing import List

class Solution:

    def combinationSumHelper(self, candidates: List[int], target: int, idx:int, suma:int, picks: List[int] , res: List[List[int]]):

        
        if suma == target:
            res.append(picks[:])
        elif suma < target:
            for i in range(idx,len(candidates)):
                suma +=  candidates[i]
                picks.append(candidates[i])
                self.combinationSumHelper(candidates, target, i, suma, picks , res)
                suma-= picks.pop() 
        


    def backtracking(self, candidates: List[int], target: int, idx:int, suma:int, picks: List[int] , res: List[List[int]]):
 
        if idx == len(candidates) or suma > target or candidates[idx] > target:
            return

        if suma == target:
            res.append(picks[:])
            return
        
        if suma < target: # Pick a candidate including himself
           suma+=candidates[idx]
           picks.append(candidates[idx])
           self.backtracking(candidates, target, idx, suma, picks, res) 
           remove = picks.pop() if len(picks) > 0 else 0
           suma-=remove            
        

        self.backtracking(candidates, target, idx+1, suma, picks, res)    
            

    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:

        candidates.sort()
        res = []

        self.backtracking(candidates,target,0,0,[],res)

        return res
    

candidates = [2,3,6,7]
target = 7

sol = Solution()
res = sol.combinationSum(candidates,target)
print(res)