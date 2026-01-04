from collections import Counter, defaultdict
from typings import List

class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        
        condition = 0
        meet = 0
        word_map = defaultdict(int)   # count the freq of each word
        
        for wrd in words:
            word_map[wrd]+=1
            condition+=1
     
        n = len(s)
        wind_size = len(words[0]) * len(words)
        wrd_len = len(words[0])

        left = 0
        right = 0
        res = []
        
        while left < (n - wind_size + 1):
            
            meet = 0
            right = left
            word_match = defaultdict(int)

            while right < (left + wind_size):
            
                word = s[right: right + wrd_len]  
                if word in word_map: 
                    word_match[word] +=1
                    if word_match[word] <= word_map[word]: # It's a meaninful word
                        meet+=1
                    else:
                       break 
                    right = right + wrd_len
                else:
                    break    

            if meet == condition:
                res.append(left)    

            left+=1    

        
        return res


s1 = "aaaaaaaaaaaa"
words1 = ["a","a","a"]

s = "barfoothefoobarman"
words = ["foo","bar"]

sol = Solution()
res = sol.findSubstring(s, words)
print(res)