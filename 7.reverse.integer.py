import math
class Solution:
    def reverse(self, x: int) -> int:
        limit = 2**31 - 1

        num = x if x > 0 else x * -1
        digits = int(math.log10(num))
        
        powright = 0
        sumation = 0
        while digits > -1:
            

            dig = (num // (10**digits)) % 10

            # if next limit - sumation > nextsum don't full limit
            nextsum = (10**powright)*dig
            if limit - sumation  < nextsum:
                return 0
            sumation +=  nextsum

            digits-=1
            powright+=1

        return sumation if x > 0 else -sumation

sol = Solution()
num = -123
res=sol.reverse(num)      

print(res)