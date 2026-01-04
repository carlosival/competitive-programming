from typing import List

class Solution:

    def __init__(self):
        self.cache = dict()

    def isPalindrome(self,s,i,j):

        while i < j:
            if s[i] != s[j]:
                return False
            i+=1
            j-=1

        return True


    def partitionNeetCode(self, s: str) -> List[List[str]]:
        res, part = [], []

        def dfs(j, i):
            if i >= len(s):
                if i == j:
                    res.append(part.copy())
                return
            
            if self.isPalindrome(s, j, i):
                part.append(s[j : i + 1])
                dfs(i + 1, i + 1)
                part.pop()
            
            dfs(j, i + 1)
        
        dfs(0, 0)
        return res

    
    def partitionHelper(self, i, s:str, palindromes: List[str],res: List[str]) -> List[List[str]]:

        if i == len(s):
            res.append(palindromes.copy())
            return
        
        for j in range(i, len(s)):
                if self.isPalindrome(s, i, j):
                    palindromes.append(s[i : j + 1])
                    self.partitionHelper(j + 1,s,palindromes,res)
                    palindromes.pop()
        
        

    def partitionMy(self, s: str) -> List[List[str]]:

        res=[]
        self.partitionHelper(0, s, [], res)
        return res

    def partition(self, s: str) -> List[List[str]]: # Top Leetcode Sol
        l = len(s)
        if l == 1:
            return [[s]]
        results = self.cache.get(s, [])
        if results:
            return results
        while l > 0:
            substr = s[0:l]
            if substr == substr[::-1]:
                result = [substr]
                if l < len(s):
                    for tail in self.partition(s[l:]):
                        results.append(result + tail)
                else:
                    results.append(result)
            l -= 1
        self.cache[s] = results
        return results
    

sol = Solution()
sol.partition("aacac")