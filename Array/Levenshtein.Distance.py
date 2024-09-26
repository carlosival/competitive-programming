import math

class LevenshteinDistance:
    
    def distance(self, src_word: str, dst_word: str ) -> int: # DP Tabular solution
        
        def solver(src_word, dst_word, dp):
            if len(src_word) == 0: 
                dp[len(dst_word)][len(src_word)] = len(dst_word)
                return len(dst_word)
            if len(dst_word) == 0:
                dp[len(dst_word)][len(src_word)] = len(src_word)
                return  len(src_word)
            if src_word[0]  == dst_word[0]:
                
                if dp[len(dst_word)][len(src_word)] == -1:
                    dp[len(dst_word)][len(src_word)] = solver(src_word[1::1], dst_word[1::1],dp)

                return dp[len(dst_word)][len(src_word)]
            
            if dp[len(dst_word)][len(src_word)] == -1:
                dp[len(dst_word)][len(src_word)] = 1 + min(solver(src_word[1::1], dst_word,dp),solver(src_word, dst_word[1::1],dp),solver(src_word[1::1], dst_word[1::1],dp)) 

            return dp[len(dst_word)][len(src_word)]
        
        
        dp = [[-1 for _ in range(len(src_word)+1)] for _ in range(len(dst_word)+1)]
        
        solver(src_word, dst_word,dp)


        return dp[len(dst_word)][len(src_word)]

         


sol = LevenshteinDistance()
word1 = "kitten"
word2 = "sitting"
res = sol.distance(word1,word2)
print(res)