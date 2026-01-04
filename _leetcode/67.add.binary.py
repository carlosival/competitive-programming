import math

class Solution:


    def addBinary(self, a: str, b: str) -> str:
        res = list()   
        curry = 0 
        
        # Niveling
        diff = len(a) -len(b)

        if diff > 0:
            strb = ''.join(['0']*diff) + b 
            stra = a

        elif diff < 0:
            stra = ''.join(['0']*abs(diff)) + a 
            strb = b

        else:
            stra = a 
            strb = b    

        # acc
        idx = len(stra)-1
        while idx > -1:
            val = int(stra[idx]) + int(strb[idx]) + curry

            match val:
                case 0:
                    # code for pattern1
                    res.append("0")
                    curry = 0
                case 1:
                    # code for pattern2
                    res.append("1")
                    curry = 0
                case 2:
                    # code for pattern2 
                    res.append("0")
                    curry = 1   
                case 3:
                    # default cas  
                    res.append("1")
                    curry = 1    

            idx-=1
        #return reverse

        if curry == 1:
            res.append("1")

        return ''.join(reversed(res))
    

sol = Solution()
a = "11"
b = "1"

res = sol.addBinary(a,b)
print(res)