

class RabinKarp:

    def rabin_karpNaive(self,word,pattern):

        right = 0    
        left = len(pattern)
        count_p = 0
        patt_hash = hash(pattern)
        while left < len(word):
            substring = word[right:left]
            if patt_hash == hash(substring):
                #Posible hash collision could exist check caracter one to one to make sure
                idx = 0
                while pattern[idx] == substring[idx]:
                    idx+=1
                if idx == len(pattern):   
                    count_p+=1
                

            right+=1
            left+=1

        return count_p
    

    def rabin_karp_patterns(self, word, patterns):

        prime = 10**9 + 7
        base = 256

        max_exp = 0
        patternMap = {}

        for pattern in patterns:
            p_hash = 0
            exp = 1
            
            for i in range(len(pattern)):
                # hash
                p_hash =  (base * p_hash + ord(pattern[i])) % prime
                # calc exp
                if i != len(pattern)-1:
                    exp = (base * exp) % prime

            max_exp = max(max_exp, exp)

            patternMap[p_hash] = (pattern, exp)


        for pattern, exp in patternMap.values():

            w_hash = 0

            for i in range(len(pattern)):
                w_hash =  (base * w_hash + ord(pattern[i])) % prime

            for i in range(len(word) - len(pattern) + 1):

                if w_hash in patternMap:

                    if pattern == word[i : i + len(pattern)]:
                        print(f"Match find in ${i}")
                
                if i < len(word) - len(pattern):
                    # Rolling Hash to process next window
                    w_hash =  ( base * (w_hash - ord(word[i]) * exp) +  ord(word[i + len(pattern)]) ) % prime



   
   
    def rabin_karp(self, word, pattern): # Rolling

        n = len(word)
        m = len(pattern)
        base = 256
        prime = 101 # could be any prime number, typically this number is used 10**9 + 7
        h = 1

        hash_pattern = 0
        hash_sub = 0

        # The value of h would be "pow(base, m-1) % prime" precalc of max exponential base
        for _ in range(m-1):

            h = (h * base) % prime

        # Calculate the hash value of pattern and first window of text
        for i in range(m):

            hash_pattern = ( base * hash_pattern + ord(pattern[i])) % prime
            hash_sub = ( base * hash_sub + ord(word[i])) % prime


        # Slide the pattern over text one by one
        for i in range(n - m + 1):
            # Check the hash values of current window of text and pattern
            if hash_pattern == hash_sub:
                # If the hash values match, check for characters one by one
                if word[i:i+m] == pattern:
                    print(f"Pattern found at index {i}")

            # Calculate hash value for next window of text Rolling Hash polimnomial Hash 
            if i < n - m:
                hash_sub = (base * (hash_sub - ord(word[i]) * h) + ord(word[i + m])) % prime

                # To demonstrate negative hash, skipping the non-negative adjustment
                print(f"Raw Hash Value (can be negative): {hash_sub}")

                # We might get negative value of text_hash, converting it to positive Ensure non-negative hash.
                # This isn't strictly necesary in python3, it always gives positive mod number
                if hash_sub < 0:
                    hash_sub += prime





word1 = "AGCATGCTGCAGTCATGCTTAGGCTA"

pattern1 = "AGC"
pattern2 = "GCA"
word = "deabcde"
pattern = "abc"

rk = RabinKarp()
#sol = rk.rabin_karp(word1,pattern1)
sol = rk.rabin_karp_patterns(word1,[pattern2])

print(sol)
