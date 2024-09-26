from functools import cache
import math

class LongestCommonSubsequence:

    @cache
    def lcs(self, str1: str, str2: str)-> int:

        if len(str1) == 0 or len(str2) == 0:
            return 0

        if str1[0] == str2[0]:
            return 1 + self.lcs(str1[1::1],str2[1::1])

        return max(self.lcs(str1[1::1],str2),self.lcs(str1, str2[1::1]))   

    def tabular_lcs(self, str1: str, str2: str)-> int:


        dp = [[ 0  for _ in range(len(str2)+1)] for _ in range(len(str1)+1)] 

        for i in range(len(str1)):
            for j in range(len(str2)):
                
                if str1[i] == str2[j]:
                    dp[i][j] = 1 + dp[i-1][j-1]
                elif str1[i] != str2[j]:
                    dp[i][j] = max(dp[i][j-1],dp[i-1][j]) 

        return dp[len(str1)-1][len(str2)-1]               


sol = LongestCommonSubsequence()
text1 = "abcde"
text2 = "ace" 
res = sol.tabular_lcs(text1,text2)
print(res)

