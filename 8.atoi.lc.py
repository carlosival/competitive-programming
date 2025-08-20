from typing import List

class Solution:

    def process_buffer(self, arr: List[int], sig: int)->int:
        Minimum	= -2147483648
        Maximum	= 2147483647
        result = 0
        if sig == 0:
            sig = 1

        
        i = 0
        while i < len(arr) and arr[i] == 0:
            i+=1     

        arr = arr[i:]

        pow = len(arr)-1
        
        if pow > 9:
            if sig > 0:
                return Maximum
            else: return Minimum
        
        for i in range(len(arr)):
            
            result+= arr[i] * 10**(pow-i)

        return result * sig if  Minimum <= result * sig <= Maximum else Maximum if sig > 0 else Minimum



    def myAtioHelper(self, s: str, idx: int,sig:int, buffer: List[int] = []) -> int:

        if idx == len(s):
            return self.process_buffer(buffer, sig)


        if s[idx]== " " and len(buffer) == 0 and sig == 0:
            return self.myAtioHelper(s, idx+1 ,sig, buffer)

        if s[idx]== "-" and len(buffer) == 0 and sig == 0:
            return self.myAtioHelper(s, idx+1 ,-1, buffer)

        if s[idx]== "+" and len(buffer) == 0 and sig == 0:
            return self.myAtioHelper(s, idx+1 ,1, buffer)

        if s[idx].isdigit():
            buffer.append(int(s[idx]))
            return self.myAtioHelper(s, idx+1 ,sig, buffer)

        return self.process_buffer(buffer, sig)

    
    def myAtoi(self, s: str) -> int:

        return self.myAtioHelper(s,0,0,[])