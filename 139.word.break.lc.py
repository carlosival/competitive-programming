from typing import List
from collections import Counter

class Solution:

    
   
    def breakHelperOK(self, i, s, wordMap, dp):
        if i in dp:
            return dp[i]
        if i == len(s):
            return True
                 
        for j in range(i, len(s)): 
            if s[i:j+1] in wordMap:
               if self.breakHelper(j+1, s, wordMap,dp):
                   dp[i] = True
                   return True
        dp[i] = False
        return False
    
    
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        word_map = Counter(wordDict)    
        dp={}
        self.breakHelper(0, s, "", word_map,dp)
        return dp[len(s)-1]


s="aaaaaaa"
wordDict=["aaaa","aaa"]

sol = Solution()
res = sol.wordBreak(s, wordDict)
print(res)