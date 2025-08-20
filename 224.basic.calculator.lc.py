class Solution:
        

        def exec_op(self, op, stack, val):
             
            if op == "-":
                stack.append(-val)
                return 
            if op == "+":
                stack.append(val)
                return 
            
            stack.append(val)

        def cal_helper(self, idx, s, stack):


                op= "+"
                n = len(s)
                digits = 0
                i = idx
                
                while i < n:
                        char = s[i]

                        if not char.isdigit() and digits != 0:
                            
                           self.exec_op(op, stack, digits)
                           digits = 0
                           op= "+"

                        if char in "-+":    
                            op = char
                        elif  char == "(":
                            pa_val, next_i = self.cal_helper(i+1, s , [])
                            self.exec_op(op, stack, pa_val)
                            op= "+"
                            digits = 0
                            i =  next_i  
                        elif char == ")":
                           
                           return sum(stack), i 

                                   
                        elif char.isdigit():
                            digits = 10*digits + int(char)   

                        i+=1      

                return sum(stack), i         

        def calculate(self, s: str) -> int:
                
                s+=' '
                res, _ = self.cal_helper(0,s,[])

                return res
                
        
s = "2147483647"
sol = Solution()
res = sol.calculate(s)
print(res)
                             





