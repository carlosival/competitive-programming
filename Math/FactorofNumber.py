import math
class NumbeFactor:


    def pairFactor(num):

        factors = []
        factors.append((1,num))

        for factor in range(1,math.sqrt(num)+1):

            if factor%num == 0:
                factors.append((factor, num//factor))

        return factors        
