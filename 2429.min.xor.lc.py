

class Solution:
    def minimizeXor(self, num1: int, num2: int) -> int:

        result = 0
        cnt_bit_num2 = 0
        
        for i in range(32):
            if (num2 & (1 << i)) != 0: 
                cnt_bit_num2 += 1

        i = 30

        while i > -1 and  cnt_bit_num2 > 0:
                if (num1 & (1 << i)) != 0:
                    cnt_bit_num2-=1
                    result = result | (1 << i) 
                i-=1
        
        i = 0
        
        while  cnt_bit_num2 > 0 and i < 32:
             
            if result & (1 << i) == 0:
                result = result | (1 << i)
                cnt_bit_num2-=1 
            
            i+=1
            

        return result
    

num1 = 1
num2 = 12

# expected 3
sol = Solution()

res = sol.minimizeXor(num1, num2)

print(res)