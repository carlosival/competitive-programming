from typing import List

import unittest

class KMP:

    """ Comlexity O(nm) Worts case for every char in word you have to compare every char in pattern """
    def kmpNaive(self, word, pattern):

        j = 0
        i = 0
        while j < len(pattern) and i < len(word):

            if word[i] == pattern[j]:
                i+=1
                j+=1
            else:
                i+=1
                j=0

        return j == len(pattern)             
    
    def lpsNeetCode(self, pattern: str) -> List:
        lps = [0 for _ in range(len(pattern))] 
        prev_idx,idx = 0,1
        while idx < len(pattern):
            if pattern[prev_idx] == pattern[idx]:
                    lps[idx] = prev_idx  + 1
                    prev_idx +=1 
                    idx+=1
            
            elif prev_idx == 0:
                   lps[idx] = 0
                   idx+=1 

            else: # I would do a while loop to backtrack inside the else case but this is more clever
                    # Move prev_idx to the last prefix boundary match 
                    prev_idx = lps[prev_idx-1]

        return lps  

    def lps0BasedMyOwnImp(self, pattern: str) -> List: # sin refactorizar
            lps = [0 for _ in range( len(pattern) +1 )]
            ext_pattern = '#'+ pattern # To make a zero pattern extension 

            idx = 1
            prev_idx = 0  
            
            while(idx < len(ext_pattern)):
                    prev_letter = ext_pattern[prev_idx]
                    letter = ext_pattern[idx]
                    if letter == prev_letter:
                        lps[idx] = prev_idx
                        prev_idx+=1
                        idx+=1
                    else:
                        prev_idx = lps[prev_idx-1]

                        if prev_idx == 0:
                            prev_idx +=1 # lo mismo que decir 0 + 1 o directamente 1
                            idx+=1
                        else:
                            prev_idx +=1
            
            return  lps
    
    def lps(self, pattern: str) -> List: # This implementation is zero index base
        lps = [0 for _ in range( len(pattern) )]

        idx = 1
        prev_idx = 0  
            
        while(idx < len(pattern)):
            
            
            if pattern[idx]  == pattern[prev_idx]: # The end of a prefix at prev_idx match with the begin of suffix at idx 
                lps[idx] = prev_idx + 1 # Because is a zero base index
                # let see if there is a bigger longer prefix suffix that match
                prev_idx +=1
                idx+=1
            elif prev_idx == 0:
                lps[idx] = 0  
                idx += 1
            else:
                prev_idx = lps[prev_idx -1]  # Backtract to see if there another prefix that ends at prev_idx' previous to resume the match  
                
        return  lps                

    def lps_r(self, pattern:str) -> List:
        
        n = len(pattern)
        lps = [0] * n

        beggin_sufix = 1
        end_prefix = 0
  
        while(beggin_sufix < n):
             
            if pattern[end_prefix] == pattern[beggin_sufix]:

                lps[beggin_sufix] = end_prefix + 1
                
                beggin_sufix+=1
                end_prefix+=1 

            elif end_prefix == 0:
                lps[beggin_sufix] = 0
                beggin_sufix+=1
            
            else:
                end_prefix = lps[end_prefix - 1]  
               

        return lps


    def kmp(self, word, pattern):
        
        lps = self.lps(pattern)

        idx_word = 0
        idx_pattern = 0
        
        while(idx_word < len(word) and idx_pattern < len(pattern)):
            if word[idx_word] == pattern[idx_pattern]:
                idx_word += 1
                idx_pattern += 1
            else:
                idx_back = idx_pattern - 1 # Where is my backtrack index to resume the pattern matching
                
                if idx_back == -1:
                    idx_word+=1 
                    idx_pattern = 0
                else:
                    idx_pattern = lps[idx_back]         
             
             
         
        return  idx_pattern == len(pattern)


# case to explain bactracking "aabaaaab" 
# case to explain LPS principe and resume pattern matching after a fail "wdsgwdsgz"

kmp = KMP()
pattern = "ll"
word = "hello"

sol = kmp.kmp(word,pattern)

print(sol)