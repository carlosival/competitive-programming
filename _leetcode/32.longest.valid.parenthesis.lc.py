from typing import List
class Solution:
    

    def __init__(self):

        self.rango: List[int] = []

    def helper(self, i: int, s: str):
        
        if -1 < i < len(s) and s[i] == '(':
            
            i_closed = self.helper(i+1, s) 

            if  i < i_closed < len(s):
                
                self.rango[i] = 1 
                self.rango[i_closed] = 1
                return self.helper(i_closed + 1, s) 
            
            return i_closed 
                
        return i

    
    def longestValidParentheses(self, s: str) -> int:

        i = 0
        self.rango = [0] * len(s)
        longest = 0
        
        while i < len(s):

            stop = self.helper(i,s)
               
            i = stop + 1
        
        acc_1 = 0

        for i in range(len(s)):

            if self.rango[i]:
                acc_1+=1
            else:
                longest = max(longest, acc_1)
                acc_1 = 0
        
        longest = max(longest, acc_1)        

        return longest
         

sol1 = Solution()
sol2 = Solution()
sol3 = Solution()
sol4 = Solution()
sol5 = Solution()
sol6 = Solution()
sol7 = Solution()
sol8 = Solution()
sol9 = Solution()
sol10 = Solution()
sol11 = Solution()
sol12 = Solution()
sol13 = Solution()
sol14 = Solution()
sol15 = Solution()
sol16 = Solution()
sol17 = Solution()
sol18 = Solution()
sol19 = Solution()
sol20 = Solution()
sol21 = Solution()
sol22 = Solution()
sol23 = Solution()
sol24 = Solution()
sol25 = Solution()
sol26 = Solution()
sol27 = Solution()
sol28 = Solution()
sol29 = Solution()
sol30 = Solution()
sol31 = Solution()
sol32 = Solution()
sol33 = Solution()
sol34 = Solution()
sol35 = Solution()

assert sol1.longestValidParentheses(")()())") == 4
assert sol2.longestValidParentheses("(()") == 2
assert sol3.longestValidParentheses("") == 0


# Basic cases
assert sol4.longestValidParentheses("()") == 2
assert sol5.longestValidParentheses("(()") == 2
assert sol6.longestValidParentheses(")()())") == 4
assert sol7.longestValidParentheses("") == 0

# No valid parentheses
assert sol8.longestValidParentheses("(((((") == 0
assert sol9.longestValidParentheses(")))))") == 0
assert sol10.longestValidParentheses(")(") == 0

# Entire string is valid
assert sol11.longestValidParentheses("()()") == 4
assert sol12.longestValidParentheses("((()))") == 6

# Complex nested/overlapping
assert sol13.longestValidParentheses("(()())") == 6
assert sol14.longestValidParentheses("()(()") == 2
assert sol15.longestValidParentheses("(()(((()") == 2
assert sol16.longestValidParentheses("(()()(()") == 4
assert sol17.longestValidParentheses("(()))())(") == 4
assert sol18.longestValidParentheses("((())())(()(()))") == 16

# Long unbalanced string
assert sol19.longestValidParentheses("(()())())()(()))(()())") == 8 # Basic cases
assert sol20.longestValidParentheses("()") == 2
assert sol21.longestValidParentheses("(()") == 2
assert sol22.longestValidParentheses(")()())") == 4
assert sol23.longestValidParentheses("") == 0

# No valid parentheses
assert sol24.longestValidParentheses("(((((") == 0
assert sol25.longestValidParentheses(")))))") == 0
assert sol26.longestValidParentheses(")(") == 0

# Entire string is valid
assert sol27.longestValidParentheses("()()") == 4
assert sol28.longestValidParentheses("((()))") == 6

# Complex nested/overlapping
assert sol29.longestValidParentheses("(()())") == 6
assert sol30.longestValidParentheses("()(()") == 2
assert sol31.longestValidParentheses("(()(((()") == 2
assert sol32.longestValidParentheses("(()()(()") == 4
assert sol33.longestValidParentheses("(()))())(") == 4


# Long unbalanced string
assert sol35.longestValidParentheses("(()())())()(()))(()())") == 8