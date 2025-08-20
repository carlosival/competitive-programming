
class SolutionGPT:
    def valid(self, group: int) -> bool:
        return 1 <= group <= 26

    def helper(self, i: int, s: str, dp) -> int:
        if i == len(s):
            return 1
        if dp[i] != -1:
            return dp[i]

        total = 0

        # Take 1 digit
        if self.valid(int(s[i])):
            total += self.helper(i + 1, s, dp)

        # Take 2 digits
        if i + 1 < len(s) and self.valid(int(s[i:i+2])):
            total += self.helper(i + 2, s, dp)

        dp[i] = total
        return total

    def numDecodings(self, s: str) -> int:
        if not s:
            return 0
        dp = [-1] * len(s)
        return self.helper(0, s, dp)


class Solution:

    def valid(self, group):

        return  0 < group < 27 or group == -20

    def helper(self, i, s, l_group)-> int:

        if i >= len(s):
            return int(self.valid(l_group))

        if not self.valid(l_group):
            return 0
        
        new = self.helper(i+1,s,int(s[i]))
        join = self.helper(i+1,s,l_group * 10 + int(s[i]))

        return join + new




          

        

    def numDecodings(self, s: str) -> int:
        
        return self.helper(0,s,-20)


s = "9"

res = Solution().numDecodings(s)