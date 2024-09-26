from typing import List
from math import floor

class Solution:
    def shortestPalindrome(self, s: str) -> str:

        return self.shortestPalindromeHelper(s,[],0,len(s)-1)

        
            

    def shortestPalindromeHelper(self, s:str, buffer: List, left, right) -> str:

        
        
        if left >= right:
            
            return ''.join(buffer) + s[left:]

        if s[left] == s[right]:
            buffer.append(s[left])
            return self.shortestPalindromeHelper(s,buffer,left+1,right-1)
        else:
            buffer.append(s[right])
            return self.shortestPalindromeHelper(s,buffer,left,right-1)


    
    def isPalindrome(self,s: str , left, right) -> int:

        if left >= right:
            return 1
        if str[left] != str[right]:
            return right
        
        return self.isPalindrome(str,left+1,right-1)


        
    
    def isPalindromeIterativo(self,s: str , left, right) -> int:
        
        while left < right and str[left] == str[right]:
            left+=1
            right-=1
            

        return 1 if left >= right else  right
    


s = "aabba"

sol = Solution()
res = sol.shortestPalindrome(s)

print(res)