

class Solution:

    def mult3and5():
        limit = 1000
        sum3 = 0
        sum5 = 0
        sumx = 0
        for i in range(3,limit,3):
            sum3+= i
        
        for j in range(5,limit,5):
            sum5+= j
    
        for x in range(15,limit,15):
              sumx+=x  

        return (sum3 + sum5) - sumx
    
sol = Solution()

res = Solution.mult3and5()

print(res)