from collections import defaultdict
from collections import deque

class Solution:

    def construct_dict(self, word_list):
        d = defaultdict(list)
        for word in word_list:
            for i in range(len(word)):
                s = f"{word[:i]}_{word[i+1:]}"
                d[s].append(word)
        return d


    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
           
        mutation_map =  self.construct_dict(wordList)   
        seen = set()

        queue = deque()

        queue.append((beginWord , 1))
        seen.add(beginWord)

        while queue:
             
            curr_word, step = queue.popleft()

            if curr_word == endWord:
                return step

            for i in range(len(curr_word)):
                    mutation = f"{curr_word[:i]}_{curr_word[i+1:]}"
                    for wrd in mutation_map[mutation]:
                        if wrd == endWord:
                            return step + 1
                        if wrd not in seen:    
                            queue.append((wrd,step + 1))
                            seen.add(wrd )
        return 0