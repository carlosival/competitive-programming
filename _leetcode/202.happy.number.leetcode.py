class Solution:
    def isHappy(self, n: int) -> bool:

        already = set()

        while n != 1:

            # Get n's pw2 digist sum
            suma = 0
            number = n
            while number > 0 :
                digit = number % 10
                suma += digit*digit 
                number //= 10
                

            
            if suma in already:
                return False 
            already.add(suma)
            n = suma
        
        return True   


sol = Solution()
res=sol.isHappy(19) 