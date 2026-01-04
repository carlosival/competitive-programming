from typing import List

class Solution:

    def backtracking(self, candidates: List[int], target: int, idx:int, suma:int, picks: List[int] , res: List[List[int]]):
 
        if suma == target:
            res.append(list(map( lambda i: candidates[i], picks)))
            return
             
        if idx == len(candidates) or suma > target or candidates[idx] > target:
            return
 
        if suma < target and (idx == 0 or  candidates[idx-1] != candidates[idx] or (len(picks) > 0 and idx - picks[-1] == 1)): 
           suma+=candidates[idx]
           picks.append(idx)
           self.backtracking(candidates, target, idx+1, suma, picks, res) 
           remove = picks.pop() if len(picks) > 0 else -1
           if remove != -1: 
            suma-=candidates[remove]            
        

        self.backtracking(candidates, target, idx+1, suma, picks, res)

    
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        res, picks = [], [] 
        candidates.sort()
        self.backtracking(candidates,target,0,0,picks,res)

        return res
    
candidates = [1]
target = 1

sol = Solution()
res = sol.combinationSum2(candidates, target)
print(res)

