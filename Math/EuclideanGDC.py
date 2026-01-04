import math
class GCD:
    # Briths also know as highest common factor hcf
    def gcdEcludianRecursive(self,num1,num2):

        assert not(num1 == num2 == 0)," Not define both number cann't be zero"    

        divisor = min(num1,num2)
        dividend = max(num1,num2)
        if divisor == 0:
            return dividend

        else:
            remainder = dividend % divisor 
            return self.gcdEcludianRecursive(remainder,divisor)
    
    # Will return the coeficient
    def gcdEcludianExtendesRecursive(elf,num1,num2):
        NotImplementedError() 
        

sol = GCD()

res=sol.gcdEcludianRecursive(1,5)
print(res)

        