class Solution:

    def palindrome_substring(self, s: str):

        mod_s = "^#" + "#".join(s) + "#$" # ^$ to avoid to check out boundary index
        n = len(mod_s)
        palin = [0] * n
        maximum = 0
        max_boundaries = [0,0]
        center = 0
        r_boundary = 0

        for i in range(1, n-1):
            
            mirror = 2 * center - i  # mirror of i around center 

            if i < r_boundary: # lookup back mechanics
                palin[i] = min(r_boundary - i, palin[mirror])


            # Expan around i    
            while mod_s[ i - (1 + palin[i])] == mod_s[i + (1 + palin[i])]:

                palin[i]+=1
            
            if maximum < palin[i]:

                maximum = palin[i]
                max_boundaries = [i - palin[i], i + palin[i]]

            # Update center
            if i + palin[i] > r_boundary:

                center = i
                r_boundary = i + palin[i]
        
        ans = ""
        
        for i in range(max_boundaries[0], max_boundaries[1] + 1): 

            if mod_s[i] not in ["^","#","$"]:
                ans+=mod_s[i]  
        return ans
    

    def longestPalindrome(self, s: str) -> str:


        return self.palindrome_substring(s)


s = "cbbd"

res = Solution().longestPalindrome(s)

print(res)