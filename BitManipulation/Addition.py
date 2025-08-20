class Solution:

    def add(self, a, b):

        carry = 0
        res = 0
        pos = 0
        
        while (a != 0 and b != 0) or carry > 0:

            bit_a =  int((a & 1) > 0)
            bit_b =  int((b & 1) > 0)
            
            res |= (bit_a ^ bit_b ^ carry) << pos

            carry = 1 if bit_a  + bit_b + carry > 1 else 0


            a >>= 1
            b >>= 1
            pos+=1

        return res

    def multiply(self, a, b):

        res = 0
        pos
        while b > 0:



sol = Solution()

print(sol.add(13,5))

