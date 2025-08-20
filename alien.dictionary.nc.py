
from typing import List
from collections import defaultdict

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        graph = defaultdict(set)
        in_degree = defaultdict(int)
        queue = []
        proc_idx_q = 0
        prev_word = None
        
        # Preprocessing  
        for w in range(len(words)):

            for c in range(len(words[w])): 

                if words[w][c] not in graph:
                    graph[words[w][c]] = set()
                    in_degree[words[w][c]] = 0 


            if prev_word:

                j = 0
                lower_len = min(len(prev_word),len(words[w]))
                
                while j < lower_len and prev_word[j] == words[w][j]:
                    j+=1

                if j < lower_len:

                    if words[w][j] not in graph[prev_word[j]]:

                        graph[prev_word[j]].add(words[w][j])

                        in_degree[words[w][j]]+=1

            prev_word = words[w]

        # values 0, without dependencies in the stack

        for key, value in in_degree.items():
            if value == 0:
                queue.append(key)

        if len(queue) == len(in_degree):
            return ""

        # Khan 

        order = ""

        while proc_idx_q < len(queue):

            node = queue[proc_idx_q]
            order+= node
            for c in graph[node]:
                in_degree[c]-=1
                if in_degree[c] == 0:
                    queue.append(c)

            proc_idx_q+=1

        return order if len(order) == len(in_degree) else ""  
    

words=["wrtkj","wrt"]
res = Solution().foreignDictionary(words)

print(res)