import math

class Solution:
    
    def minDistance(self, word1: str, word2: str) -> int:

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
        
        dp = [[-1 for _ in range(len(word1)+1)] for _ in range(len(word2)+1)]
        
        solver(word1, word2, dp)

        return dp[len(word2)][len(word1)]


sol = Solution()
word1 = "horse"
word2 = "ros"
res = sol.minDistance(word1,word2)
print(res)