import math

class Solution:

     
    def helper(self, n, minp):

        if n == 0:
            return 0

        if minp[n] != int(10e4+1):
            return minp[n]
        
        perfect = 1
        i = 1
        while perfect <= n:
            
            minp[n] = min( 1 + self.helper( n - perfect, minp), minp[n])
            i+=1
            perfect = i**2
        
        return minp[n]

    def numSquares(self, n: int) -> int:
        
        minp = [int(10e4+1)] * (n+1)
        self.helper( n, minp)
        return minp[n]
    
n = 13


sol = Solution()

res = sol.numSquares(n)
print(res)