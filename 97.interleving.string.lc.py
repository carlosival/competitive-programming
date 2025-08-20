import functools



class Solution:

    def helper(self, i_s1, i_s2, s1,s2,s3 , dp) -> bool:
        if i_s1 + i_s2 == len(s3):
            return  i_s1 == len(s1) and i_s2 == len(s2)

        if (i_s1,i_s2) in dp:
            return dp[(i_s1,i_s2)]

        if i_s1 < len(s1) and s1[i_s1] == s3[i_s1 + i_s2] and self.helper(i_s1+1, i_s2, s1, s2, s3,dp):
            return True

        if i_s2 < len(s2) and s2[i_s2] == s3[i_s1 + i_s2] and self.helper(i_s1, i_s2+1, s1, s2 ,s3 ,dp):
            return True

        dp[(i_s1,i_s2)] = False
        return False 

    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        return self.helper(0,0,s1,s2,s3, {})


s1 = "aabcc"
s2 = "dbbca"
s3 = "aadbbcbcac"


sol = Solution()

res = sol.isInterleave(s1,s2,s3)
        