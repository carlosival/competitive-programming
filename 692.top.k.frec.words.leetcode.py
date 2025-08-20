import math
from typing import List

class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:

        map_words = {}  # Use a Trie to count frec of words with cache improvement

        # Crear una lista de "botes" vacíos
        n = len(words)
        buckets = [[] for _ in range(n+1)]

        # Get frec of words
        for word in words:
            if word not in map_words:
                map_words[word] = 0
            map_words[word] += 1
        
        # Set array of frec        
        for word in map_words.keys():
            buckets[map_words[word]].append(word)
        

           
        # Ordenar cada bote individualmente (usando build in sort())
        for bucket in buckets:
            bucket.sort()

        # Concatenar los k elements
        result = []
        
        
        for i in range(len(buckets)-1,-1,-1):
            for j in range(len(buckets[i])):

                result.append(buckets[i][j])
                if len(result) == k:
                    return result
        
        return result
    

words = ["i","love","leetcode","i","love","coding"]
k = 2

sol = Solution()
res = sol.topKFrequent(words,k)