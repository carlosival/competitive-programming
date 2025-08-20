
import sys
class Solution:

    def permutation(self, n):

        if n == 1:
            return "1"
        if n < 4:
            return "NO SOLUTION"

        if n == 4:
             return "2 4 1 3"

        per = [0] * n

        num = 1

        for i in range(0,n,2):

            per[i] = num
            num+= 1

        for i in range(1,n,2):  

            per[i] = num
            num+= 1

        return " ".join(map(str, per))
    

sol = Solution()

n = int(sys.stdin.readline())

print(sol.permutation(n))