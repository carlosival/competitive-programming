import math

class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        
        n = len(a)
        m = len(b)
        cnt = 0
 

        #Hash B

        prime = 10**9 + 7
        base = 26

        b_hash = 0

        for i in range(m):
                # hash
                b_hash =  (base * b_hash + ord(b[i])) % prime

        # Hash A up to B lenght = m

        a_hash = 0

        while cnt < m: 

            a_hash =  (base * a_hash + ord(a[cnt%n])) % prime  
            
            cnt+=1
            

        
        if a_hash == b_hash:

            idx = 0   

            while idx_a < cnt + m and a[(idx_a%cnt)] == b[idx_b]:
                idx_a+=1
                idx_b+=1
                
            
            if idx_b == cnt:
                
                return math.ceil( cnt / n)
                
        limit = cnt+m+1    
        #exp = base * (m - 1) % prime  
        exp = pow(base, m - 1, prime)
        # Hash exist only n+1 rotation 
        while cnt < limit:
             
            # Rolling Hash 
            a_hash =  ((a_hash - ord(a[(cnt%n)]) * exp ) * base   + ord(a[cnt%n]) ) % prime 
            cnt+=1
            
            if a_hash == b_hash:

                idx_b = 0 
                idx_a = cnt    

                while idx_b < m and a[(idx_a%n)] == b[idx_b]:
                    idx_a+=1
                    idx_b+=1
                
                if idx_b == m:
                    
                    return math.ceil( cnt / n)
           
             

        return -1
    

a = "abab"
b = "aba"

res = Solution().repeatedStringMatch(a,b)
print(res)