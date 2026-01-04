import math

class Solution:

    def characterReplacementTPLC(self, s: str, k: int) -> int:
        n = len(s)
        counter = [0] * 26
        start = 0
        max_count = 0

        ORD_A = 65

        for end in range(n):
            end_key = ord(s[end]) - ORD_A
            counter[end_key] += 1

            if max_count < counter[end_key]:
                max_count = counter[end_key]

            if end - start + 1 > k + max_count:
                start_key = ord(s[start]) - ORD_A
                counter[start_key] -= 1
                start += 1

        return n - start


    def characterReplacementTLE(self, s: str, k: int) -> int:
        
        n = len(s)

        if k >= n-1:
            return n

        longest = 0
        
        i = 0
        next_i = -1

        while i < n:
            char = s[i]
            start = i
            skip = k
            next_i = -1
            while i+1 < n and (char == s[i+1] or skip > 0):
                if char != s[i+1]:
                    if skip == k:
                       next_i = i+1 
                    skip -= 1
                i+=1

            # if I don't consume all weird char add k caracter backward if it's posible
            if start - skip >= 0:
                start -= skip
            else:
                start = 0     

            i+=1
            
            longest = max(longest, i - start) 

            if next_i !=-1 and i < n:  
                i = next_i

        return longest
    
    def characterReplacement(self, s: str, k: int) -> int:
        
        longest = 0
        charSet = [0] * 26
        l ,r = 0, 0
        

        def max_frec():
            top_frec = 0

            for frec in charSet:

                top_frec = max(frec,top_frec)

            return top_frec
        
        while r < len(s):

            charSet[ ord(s[r]) - ord('A')]+=1 

            if r-l+1 - max_frec() <= k:
                     
                longest = max(r-l+1,longest)  
                    
                    
            while r-l+1 - max_frec() > k:
                charSet[ ord(s[l]) - ord('A')]-=1 
                l+=1

            r+=1

        return longest


s = "AABABBA"
k = 1

sol = Solution()
sol.characterReplacement(s,k)              

