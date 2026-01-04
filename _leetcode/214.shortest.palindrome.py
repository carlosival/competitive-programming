class Solution:
    def shortestPalindrome(self, s: str) -> str:

        mod_s = s + "#" + s[::-1]

        lps_lookup = self.lps(mod_s)

        end_longest_palindrome = lps_lookup[-1]

        return s[end_longest_palindrome::][::-1] + s



    def lps(self, s):

        lps = [0] * len(s)

        i = 1
        lenght = 0 # Longest Prefix_Suffix Size up to i

        while i < len(s):

            if s[i] == s[lenght]:

                lenght+=1    
                lps[i] = lenght
                i+=1
            
            elif lenght == 0:

                lps[i] = lenght
                i+=1
            
            else:

                lenght = lps[lenght -1]

        return lps


s = "aaacaaaaac"

sol = Solution()
res = sol.lps(s)

print(res)