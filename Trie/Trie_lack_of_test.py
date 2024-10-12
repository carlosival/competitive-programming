class Node:

    def __init__(self):
        self.keys = {}
        self.is_word = False

    def set_word(self):
        self.is_word = True
        
    def is_word(self):
        return self.is_word    

class Trie:
    def __init__(self):
        self.root = Node()

    def add(self, word):

        curr_node = self.root

        for letter in word:
            if letter not in curr_node.keys:  
                curr_node.keys.update({letter: Node()}) 
            curr_node = curr_node.keys.get(letter) 

        curr_node.set_word() 

    def is_word(self, word):

        curr_node = self.root

        for letter in word:

            if letter not in curr_node.keys:
                return False
            curr_node = curr_node.keys.get(letter)

        return curr_node.is_word  

    def is_prefix(self, prefix):
        curr_node = self.root

        for letter in prefix:
            if letter not in curr_node.keys:
                return False
            curr_node = curr_node.keys.get(letter)
        return True    



    def search(self, word): # DFS style search with inclution of any caracter "."
        curr_node = self.root
        stack = [(0,curr_node)]
        idx = 0
        while len(stack) == 0 and idx < len(word):
            idx, curr_node = stack.pop()
            if word[idx] == ".":
                for node in curr_node.keys:
                    stack.append((idx+1,node))

            elif word[idx] in curr_node.keys:
                stack.append((idx+1,curr_node))
            
        return idx == len(word)