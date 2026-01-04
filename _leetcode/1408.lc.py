from typing import List
from collections import Counter

class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:

        mapWords = Counter(words)
        subs_set = set()

        for wrd in words:
            for i in range(len(wrd)):
                subs = ""
                for j in range(i,len(wrd)):
                    subs += wrd[j]

                    if subs in mapWords and len(subs) < len(wrd):
                        subs_set.add(subs)

        return list(subs_set)
    

words = ["mass","as","hero","superhero"]

sol = Solution()
res = sol.stringMatching(words)

print(res)
