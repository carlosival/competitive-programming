

class RabinKarp:

    def rabin_karp(self,word,pattern):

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
    

word = "AGCATGCTGCAGTCATGCTTAGGCTA"

pattern = "GCT"

rk = RabinKarp()
sol = rk.rabin_karp(word,pattern)

print(sol)
