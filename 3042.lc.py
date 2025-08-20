from typing import List

class Solution:

    def isPrefix(self, str1, str2):
        for i in range(len(str2)): 
            subs= ""
            for j in range(i, len(str2)):
                subs+=str2[j]

                if str1 == subs:
                    return True
        return False

    def isSuffix(self, str1, str2): 

        for i in range(len(str2)-1,-1,-1): 
            subs= ""
            for j in range(i,-1,-1):
                subs+=str2[j]

                if str1 == subs:
                    return True
        
        return False

    def isPrefixAndSuffix(self, str1, str2) -> bool:

        if len(str1) > len(str2):
            return False

        return self.isPrefix(str1,str2) and self.isSuffix(str1,str2)

        
    
    def countPrefixSuffixPairs(self, words: List[str]) -> int:

        res = 0
        for i  in range(len(words)):
            for j in range(i+1, len(words)):
                str1 = words[i]
                str2 = words[j]
                if len(str1) < len(str2) and str2.startswith(str1) and str2.endswith(str1):
                        res += 1

        return res
    

words = ["a","aba","ababa","aa"]

sol = Solution()

res = sol.countPrefixSuffixPairs(words)

print(res)