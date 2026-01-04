class Solution:
    def reorderSpaces(self, text: str) -> str:

        words = []
        count_spaces = 0
        word_builder = ""
        
        for i, char in enumerate(text):

            if char !=  " ":
                word_builder += char
                if i == len(text)-1:
                    words.append(word_builder) # str(x)
                    word_builder = ""  
            else:
                count_spaces+=1

                if i-1 > -1 and text[i-1] != " ":
                    words.append(word_builder) # str(x)
                    word_builder = ""
        
       
        
        if (len(words) -1) == 0:
            return words[0] + " " * count_spaces
        
        trailing_space = count_spaces % (len(words) -1)
        space_between = count_spaces // (len(words) -1)
        


        res = ""

        for i in range(len(words)-1):
            wrd = words[i] + " " * space_between
            res+=wrd
            

        last_word = words[-1] + " " * trailing_space    
        res+=last_word


        return res
    

text = "a b c "
sol = Solution()
res = sol.reorderSpaces(text)