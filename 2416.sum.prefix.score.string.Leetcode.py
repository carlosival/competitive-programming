from typing import List

class Node:

    def __init__(self):
        self.keys = {}
        self.is_end_of_word = False
        self.score = 0

    def set_word(self):
        self.is_end_of_word = True
        
    def is_word(self):
        return self.is_end_of_word    

class Trie:
    def __init__(self):
        self.root = Node()

    def add(self, word):

        curr_node = self.root

        for letter in word:
            if letter not in curr_node.keys:  
                curr_node.keys[letter] = Node() 
            curr_node = curr_node.keys[letter]
            curr_node.score += 1 

        curr_node.set_word() 

     
    def pick_scores(self,terms):

        scores = [0] * len(terms)

        for idx in range(len(terms)):
            curr_node = self.root
            sumall = curr_node.score
            for letter in terms[idx]:
              curr_node = curr_node.keys[letter]
              sumall+= curr_node.score
            scores[idx] = sumall

        
        return scores


class Solution:
    def sumPrefixScores(self, words: List[str]) -> List[int]:

        trie = Trie()

        for word in words:

            trie.add(word)

        return trie.pick_scores(words)
    

words = ["abcd"]

sol = Solution()

res = sol.sumPrefixScores(words)

print(res)