import math

class Solution:


    def double_check(self, idx, a , b):
        
        n = len(a)
        i = idx
        j = 0

        right = len(b)

        while j < right:
            if a[(i%n)] != b[j]:
                return False
            i+=1
            j+=1

        return True    

    def lps(self,pattern):

            n = len(pattern)      
            lps = [0] * n # Longest Prefix  that is a Suffix ending at i
            i = 1
            j = 0
            while i < n:

                if pattern[i] == pattern[j]:

                    lps[i] = j + 1
                    i+=1
                    j+=1
                
                elif j == 0:
                    lps[i] = 0
                    i+=1
                else:

                    j = lps[j-1]
            
            return lps

    def repeatedStringMatchKMP(self, a: str, b: str) -> int:
        
        q = math.ceil(len(b)/len(a))
        n = len(a)
        lps = self.lps(b)
        j = 0
        i = 0

        while i < n * (q + 1):


            if a[(i%n)] == b[j]:
                i+=1
                j+=1 
                if j == len(b):
                    return math.ceil(i/n)
            elif j == 0:
                i+=1
            else:
                j = lps[j-1]

        return -1 
    

    def repeatedStringMatchHash(self, a: str, b: str) -> int:
        
        n = len(a)
        m = len(b)
        

        prime = 10**9 + 7
        base = 26
        exp = 1

        a_hash = 0
        b_hash = 0

        # Calculate the hash value of pattern and first window of text
        for i in range(m):

            a_hash = ( base * a_hash + ord(a[i%n])) % prime
            b_hash = ( base * b_hash + ord(b[i])) % prime

            # The value of h would be "pow(base, m-1) % prime" precalc of max exponential base
            if i != m-1: # same as 0 != m-1-i  build power fo base and keep low with mod prime the last element of the list
                exp = (exp * base) % prime

        
        limit = (math.ceil(len(b)/len(a)) + 1) * n

        for i in range(m, limit):

            if a_hash == b_hash and self.double_check(((i - m ) % n),a,b):

                return math.ceil( i / n)
             
            # Rolling Hash 
            a_hash =  ( ((a_hash - ord(a[ ((i - m ) % n ) ]) * exp ) * base )  + ord(a[i % n]) ) % prime 

            
        return -1
    

s = Solution()

#print(s.repeatedStringMatchHash("abcd", "cdabcdab"))  # 3
#print(s.repeatedStringMatchHash("a", "aa"))           # 2
#print(s.repeatedStringMatchHash("abc", "wxyz"))       # -1
print(s.repeatedStringMatchHash("abab", "bababab"))   # 2