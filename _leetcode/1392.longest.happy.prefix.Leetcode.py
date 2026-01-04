import math

class Solution:
    def longestPrefix(self, s: str) -> str:

        max_length = 0
        lps = [0 for _ in range(len(s))]
        idx = 1 
        prev_idx = 0
        
 
        while idx < len(s):

            if s[idx]  == s[prev_idx]: # The end of a prefix at prev_idx match with the begin of suffix at idx 
                lps[idx] = prev_idx + 1 # Because is a zero base index
                # let see if there is a bigger longer prefix suffix that match
                max_length = max(prev_idx + 1,max_length)
                prev_idx +=1
                idx+=1
            elif prev_idx == 0:
                lps[idx] = 0  
                idx += 1
                
            else:
                prev_idx = lps[prev_idx -1]  # Backtract to see if there is another shorter prefix that ends at prev_idx' previous to resume the match  
                
        
        return  s[:prev_idx] 
    

sol = Solution()
s = "acacaabac"

res = sol.longestPrefix(s)

print(res)