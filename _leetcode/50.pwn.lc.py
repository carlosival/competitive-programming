class Solution:

    def helper_pw(self, x, n):
        
        if n == 0: return 1
        if x == 0: return 0

        res = self.helper_pw(x, n // 2)

        if n % 2 == 0:
            return res * res
        else: 
            return res * res * x


    def myPow(self, x: float, n: int) -> float:
        
        if n == 0: return 1
        if x == 0: return 0

        if n < 0:
            x = 1/x
        
        pw = abs(n)
        res = 1
        
        while pw > 0:
            if pw & 1:
                res *= x
            x*= x
            pw >>= 1
        

        return res
    

        if x == 0:
            return 0
        if n == 0:
            return 1
        
        res = 1
        power = abs(n)
        
        while power:
            if power & 1:
                res *= x
            x *= x
            power >>= 1
        
        return res if n >= 0 else 1 / res



        
    def myPowRecursive(self, x: float, n: int) -> float:
        
        if n < 0:
            x = 1/x

        return self.helper_pw(x, abs(n))



    def myPowNeetcodeSolution(self, x: float, n: int) -> float:
        
        def helper(x, n):
            if x == 0:
                return 0
            if n == 0:
                return 1

            res = helper(x * x, n // 2)
            return x * res if n % 2 else res

        res = helper(x, abs(n))
        return res if n >= 0 else 1 / res
    

sol = Solution()

x = 2.00000
n = 10

res = sol.myPowRecursive(x,n)
print(res)