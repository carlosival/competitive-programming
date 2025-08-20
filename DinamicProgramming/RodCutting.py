class Solution:

    def dfs(self, rod_remainder: int, cut_val, memo)->int:

        if rod_remainder == 0:
            return 0
        if rod_remainder in memo:
            return memo[rod_remainder] 
        
        max_take = cut_val[rod_remainder-1]

        for l in range (rod_remainder):

            if rod_remainder - l+1 > -1:

                max_take = max(max_take,  cut_val[l] + self.dfs(rod_remainder-(l+1),cut_val,memo))

        memo[rod_remainder] = max_take

        return max_take       


    def rodCutting(self, cut_val:list)->int:
        
        L = len(cut_val)

        res = self.dfs(L, cut_val, {}) 

        return res


values = [1,10,13,18,20,31,32]

sol = Solution()

res = sol.rodCutting(values)

print(res)