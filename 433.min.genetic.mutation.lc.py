from typing import List
from collections import Counter, deque


class Solution:

    def mutations(self, gene):
            for i in range(len(gene)):
                for g in range(97, 123):
                    if gene[i] != g:
                        yield f"{gene[:i]}{g}{gene[i + 1:]}"


    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
         

        word_map = Counter(bank)
        
        
        if endGene not in word_map:
            return -1
        
        queue = deque()

        queue.append((startGene , 0))

        while queue:
             
            node  = queue.popleft()
        
            curr_gen, step  = node

            if curr_gen == endGene:
                return step

            for mutation in self.mutations(curr_gen):
                if mutation in word_map:
                    queue.append((mutation, step+1))
                 
            del word_map[curr_gen]
            

        return -1
    

startGene = "AACCGGTT"
endGene = "AACCGCTA"
bank = ["AACCGGTA","AACCGCTA","AAACGGTA"]

sol = Solution()
res = sol.minMutation(startGene,endGene,bank)


         
