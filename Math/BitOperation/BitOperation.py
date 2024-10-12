class BitOp:

    def negation(self, x:int)-> int:
        # Every bit shift the value
        # You need to add one to the result because 2 Complement
        return ~x + 1
    
    def add(self,num1:int,num2:int)-> int: 
        
        a = num1
        b = num2
        if a == 0: 
            return b
        
        while b != 0:
            
            tmp = a
            a = a ^ b
            b = (tmp & b) << 1

        
        return a    


    def sustraction(self,num1:int,num2:int)-> int: 
        
        a = num1
        b = num2
        if a == 0: 
            return b
        
        
        while b != 0:
            
            tmp = a
            a = a ^ b
            b = (tmp & b) << 1

        
        return a



sol = BitOp()

res = sol.add(3,9)

print(res)