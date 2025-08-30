class TrieNode:

    def __init__(self):
        self.keys = {}
        self.end = False

    def set_word(self):
        self.end = True
        
    def is_word(self):
        return self.end    



class SuffixTree:

    

## Ineficient m(m+1)/2 node where m is the str's length

class SuffixTrie:

    def __init__(self):
        self.root = TrieNode()

    def add(self, word: str):

        curr_node = self.root
        back = [] 
        front = [curr_node]
        
        for char in word:



        curr_node.set_word()


class PrefixTrie:
    
    def __init__(self):
        self.root = TrieNode()

    def add(self, word: str):

        curr_node = self.root

        for letter in word:
            if letter not in curr_node.keys:  
                curr_node.keys[letter] = TrieNode() 
            curr_node = curr_node.keys[letter] 

        curr_node.set_word() 

    def is_word(self, word):

        curr_node = self.root

        for letter in word:

            if letter not in curr_node.keys:
                return False
            curr_node = curr_node.keys[letter]

        return curr_node.is_word()  

    def is_prefix(self, prefix):
        
        curr_node = self.root

        for letter in prefix:
            if letter not in curr_node.keys:
                return False
            curr_node = curr_node.keys[letter]
        return True    



    def search(self, word): # DFS style search with inclution of any caracter "."
        curr_node = self.root
        stack = [(0,curr_node)]
        idx = 0
        while stack and idx < len(word):
            idx, curr_node = stack.pop()
            if word[idx] == ".":
                for key in curr_node.keys:
                    stack.append((idx+1,curr_node.keys[key]))

            elif word[idx] in curr_node.keys:
                stack.append((idx+1,curr_node))
            
        return idx == len(word)