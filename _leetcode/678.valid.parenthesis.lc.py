
from functools import cache

class Solution:
    
    # O(3^n)
    def dfsMessy(self, i, s, open) -> bool:
  
        if i == len(s):
            if open == 0:
                return True
            
            return False
        
        if s[i] == "(":
            return self.dfs(i+1,s,open+1)
        elif s[i] == ")":
            return self.dfs(i+1,s,open-1)
        
        else:
            for j in range(3):

                o = open
                if j == 0:
                    o+=1
                if j == 1:
                    o-=1    


                if  self.dfs(i+1, s ,o):
                    return True
            
                if j == 0:
                    o-=1
                if j == 1:
                    o+=1  

            return False

    
    # O(2^n) Memoization How many state are visited
    def dfs(self, i, s, open,dp):

        def get_actions(chr,open):

            if chr == "*":
                return [0,1,2]
            if chr == "(":
                return [0]
            if chr == ")" and open > 0:
                return [1]
            return []

        if open < 0:
            return False
        if len(s) == i:
            return open == 0 

        if (i,open) in dp:
            return dp[(i,open)]
        
        dp[(i,open)] = False

        for action in get_actions(s[i],open):

            if action == 0:
               dp[(i,open)] = dp[(i,open)] or self.dfs(i+1,s,open+1,dp)
            elif action == 1:
               dp[(i,open)] = dp[(i,open)] or self.dfs(i+1,s,open-1,dp) 
            else:  
               dp[(i,open)] = dp[(i,open)] or self.dfs(i+1,s,open,dp)       



        return dp[(i,open)]



    
    def dfsMemoGPT(self, i, s, open, dp) -> bool:
        # Avoid negative open values
        if open < 0:
            return False

        # Base case: end of string
        if i == len(s):
            return open == 0  # Only valid if all open brackets are closed

        # Memoization check
        if (i, open) in dp:
            return dp[(i, open)]

        # If current character is an opening bracket
        if s[i] == "(":
            dp[(i, open)] = self.dfsMemo(i + 1, s, open + 1, dp)
        # If current character is a closing bracket
        elif s[i] == ")":
            dp[(i, open)] = self.dfsMemo(i + 1, s, open - 1, dp)
        # If current character is a star '*'
        else:
            # Try all possibilities for '*'
            dp[(i, open)] = (
                self.dfsMemo(i + 1, s, open + 1, dp) or  # Treat '*' as '('
                self.dfsMemo(i + 1, s, open - 1, dp) or  # Treat '*' as ')'
                self.dfsMemo(i + 1, s, open, dp)         # Treat '*' as empty
            )

        return dp[(i, open)]
    
    
    def dfsMemo(self, i, s, open, dp) -> bool:
        if i == len(s):
            if open == 0:
                return True
            
            return False
        
        if dp[i][open] != None:
            return dp[i][open]

        if s[i] == "(":
            dp[i][open] = self.dfsMemo(i+1, s, open+1, dp)
        elif s[i] == ")":
            dp[i][open] = self.dfsMemo(i+1, s, open-1, dp)
        
        else:

            dp[i][open] = False    
            
            for j in range(3):

                if j == 0:
                    if  self.dfsMemo(i+1, s , open+1, dp):
                        dp[i][open] = True
                if j == 1 and open != 0:
                    if  self.dfsMemo(i+1, s , open-1, dp):
                        dp[i][open] = True  

                if  self.dfsMemo(i+1, s , open, dp):
                    dp[i][open] = True
            

        return dp[i][open]


    def checkValidString(self, s: str) -> bool:
        return self.dfs(0,s,0,{})
    
    
    
    # O(n) Time 
    # O(n) Space
    def checkValidStringSpaceN(self, s: str) -> bool:
        
        open = []
        asterick = []

        for i, chr in enumerate(s):
              
                if chr == "(":
                    open.append(i)
                elif chr == "*":
                    asterick.append(i)
                else:
                    if open:
                        open.pop()
                    elif asterick:
                        asterick.pop()
                    else:
                        return False        
        while open and asterick and asterick[-1] > open[-1]:
            asterick.pop()
            open.pop()              
    

        return len(open) == 0
    
    # O(n) Time 
    # O(1) Space
    def checkValidStringOtptimal(self, s: str) -> bool:
        n = len(s)
        left = 0
        right = n-1

        cnt_open = 0
        cnt_close = 0

        while left < n and right > -1:             
    
            if s[left] == "(" or s[left] == "*":
                cnt_open+=1
            else:
                cnt_open-=1

            if s[right] == ")" or s[right] == "*":    
                cnt_close+=1
            else:
                cnt_close-=1    

            if cnt_open < 0 or cnt_close < 0:

                return False

        return True

s = "(*))"

sol = Solution()
res = sol.checkValidString(s)
print(res)