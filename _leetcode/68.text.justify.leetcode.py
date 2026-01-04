from typing import List

class Solution:

    def leftJustify(self, words:List[str], spaces:int) -> str:
            
                # Justify end line
                if len(words) == 1:
                    return words[0]  + " " * spaces


                idw = 0
                while idw < len(words):
                    if spaces > 0 and idw < len(words)-1:
                        words[idw] += " " 
                        spaces -=1  

                    idw+=1

                words[-1] += " " * spaces

                # insert a Line
                return  "".join(words)
                
    def leftrightJustify(self, words:List[str], spaces:int) -> str:
            
                idw = 0
                while spaces > 0:
                    if  idw < (len(words) - 1):   
                        words[idw] += " "
                        spaces-=1

                    
                    idw+=1
                    idw%= len(words)

                
                return "".join(words)

    
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:


        word_buffer = []
        cant_words = 0
        curr_width = 0
        lines = []
        i = 0
        while i  < len(words):
            word = words[i]
            if len(word) + curr_width + cant_words <= maxWidth:

                cant_words+=1
                curr_width+=len(word)
                word_buffer.append(word)
                i+=1
            else:
                
                # Justify

                if len(word_buffer) == 1:
                    line = self.leftJustify(word_buffer, maxWidth - curr_width )
                else:
                    line = self.leftrightJustify(word_buffer, maxWidth - curr_width )

                lines.append(line)
                
                # Reset
                word_buffer = []
                cant_words = 0
                curr_width = 0

        if len(word_buffer) > 0:
                
                # Justify
                line = self.leftJustify(word_buffer, maxWidth - curr_width )

                lines.append(line)

                # Reset
                word_buffer = []
                cant_words = 0
                curr_width = 0


        return lines
                



words = ["This", "is", "an", "example", "of", "text", "justification."]
maxWidth = 16

sol = Solution()
res = sol.fullJustify(words, maxWidth)

print(res)

