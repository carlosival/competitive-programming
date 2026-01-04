class Node:

    def __init__(self):
        self.keys = {}
        self.is_end_word = False

    def set_word(self):
        self.is_end_word = True
        
    def is_word(self):
        return self.is_end_word  

class WordDictionary:

    def __init__(self):
        self.root = Node()
        

    def addWord(self, word: str) -> None:
        curr_node = self.root

        for letter in word:
            if letter not in curr_node.keys:  
                curr_node.keys.update({letter: Node()}) 
            curr_node = curr_node.keys.get(letter) 

        curr_node.set_word()
        
    

    def search(self, word: str) -> bool:
        curr_node = self.root
        stack = [(0,curr_node)]
        

        while len(stack) > 0:
            idx, curr_node = stack.pop()
            if idx == len(word) and curr_node.is_word():
                return  True

            elif idx < len(word) and word[idx] == ".":
                for letter in curr_node.keys:
                    stack.append((idx+1,curr_node.keys[letter]))   
                    
            elif idx < len(word) and word[idx] in curr_node.keys:
                stack.append((idx+1, curr_node.keys[word[idx]]))

            
        return False
        


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)

wordDictionary = WordDictionary()
wordDictionary.addWord("xgvk")
wordDictionary.addWord("wykzbvwdsoyfowqicymzd")
wordDictionary.addWord("xajbtjyjuwgoynjgu")
res1= wordDictionary.search("..")# return False
