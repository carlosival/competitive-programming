
closet_map = {
        "(" : ")",
        "{" : "}",
        "[" : "]",
}

class Solution:

    
    def helper(self, i: int, s: str)->int:
        

        if -1 < i < len(s) and s[i] in ['(','[','{'] :
            
            i_closet = self.helper(i+1, s) 

            if  -1 < i_closet < len(s) and closet_map[s[i]] == s[i_closet]: 
                return self.helper(i_closet + 1, s)

            return -1    
        
        return i

    
    def isValid(self, s: str) -> bool:

        idx = self.helper(0,s)

        return idx == len(s)
    

s = "([])" # True
s1 = "("   # False 
s2 = ")"   # False
s3 = "()[]{}" # True
s4 = "{[]}"         # True – Nested brackets
s5 = "(([]){})"     # True – Nested and mixed brackets
s6 = ""             # True – Empty string is considered valid
s7 = "(((((())))))" # True – Properly nested parentheses
s8 = "[({})]"       # True – Properly nested and closed brackets
s9  = "(]"          # False – Mismatched brackets
s10 = "([)]"        # False – Wrong order of closing
s11 = "{"           # False – Unclosed bracket
s12 = "(()"         # False – Unmatched opening bracket
s13 = "())"         # False – Unmatched closing bracket
s14 = "[(])"        # False – Incorrect nesting
s15 = "((((((("     # False

assert Solution().isValid(s) is True
assert Solution().isValid(s1) is False
assert Solution().isValid(s2) is  False
assert Solution().isValid(s3) is True
assert Solution().isValid(s4) is True
assert Solution().isValid(s5) is True
assert Solution().isValid(s6) is True
assert Solution().isValid(s7) is True
assert Solution().isValid(s8) is True

assert Solution().isValid(s9) is False
assert Solution().isValid(s10) is False
assert Solution().isValid(s11) is False
assert Solution().isValid(s12) is False
assert Solution().isValid(s13) is False
assert Solution().isValid(s14) is False
assert Solution().isValid(s15) is False