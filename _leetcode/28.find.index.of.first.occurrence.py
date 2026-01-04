from typing import List


class Solution:

    def kmp(self, s, p):

            lps = self.lps(p)
            j = 0
            i = 0
            
            while i < len(s):

                if s[i] == p[j]:
                    i+=1
                    j+=1
                    if j == len(p):
                        return i - j
                    
                elif j == 0:
                    
                    i+=1

                else:
                    j = lps[j-1]    

            return -1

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

    def strStr(self, haystack: str, needle: str) -> int:


        return self.kmp( haystack, needle)



class Solution1:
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


haystack = "leetcode"
needle = "leeto"

res = sol.strStr(haystack,needle)