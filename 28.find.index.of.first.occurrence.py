from typing import List

class Solution:
    def lps(self, pattern: str) -> List: 
        lps = [0 for _ in range( len(pattern) )]

        idx = 1
        prev_idx = 0  
            
        while(idx < len(pattern)): 
            
            if pattern[idx]  == pattern[prev_idx]:  
                lps[idx] = prev_idx + 1 
                
                prev_idx +=1
                idx+=1
            elif prev_idx == 0:
                lps[idx] = 0  
                idx += 1
            else:
                prev_idx = lps[prev_idx -1]  
                
        return  lps 
    
    def strStr(self, haystack: str, needle: str) -> int:

        pattern = needle
        word = haystack

        lps = self.lps(pattern)

        idx_word = 0
        idx_pattern = 0
        
        while(idx_word < len(word) and idx_pattern < len(pattern)):
            if word[idx_word] == pattern[idx_pattern]:
                idx_word += 1
                idx_pattern += 1
            else:
                idx_back = idx_pattern - 1
                
                if idx_back == -1:
                    idx_word+=1 
                    idx_pattern = 0
                else:
                    idx_pattern = lps[idx_back]         
             
             
         
        return  idx_word - idx_pattern if idx_pattern == len(pattern) else -1
    


sol = Solution()


haystack = "mississippi"
needle = "issip"

res = sol.strStr(haystack,needle)