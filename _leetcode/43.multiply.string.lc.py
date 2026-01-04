class Solution:
    def multiply(self, num1: str, num2: str) -> str:

        n = len(num1)

        m = len(num2)

        suma = 0
        i = n
        while i > 0:
            j = m
            while j > 0:

                suma+=int(num1[n - i]) * 10 ** (i-1) * int(num2[m - j]) * 10 ** (j-1)
                j-=1

            i-=1
        
        return str(suma)
    

num1 = "2" 
num2 = "3"

res = Solution().multiply(num1, num2)