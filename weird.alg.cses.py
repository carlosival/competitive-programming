import sys

class Solution:

    def weird(self,n, line):

        if n == 1:
            print(f"{line} {1}")
            return
        
        if n % 2 == 0:

            line = f"{line} {str(n) }"
            self.weird(n//2, line)
        else:

            line = f"{line} {str(n) }"
            self.weird(n*3 + 1, line)




sol = Solution()

n = sys.stdin.read()

sol.weird(int(n),"")