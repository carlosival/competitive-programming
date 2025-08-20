class Solution:

    def palindrome_substring(self, s: str):

        mod_s = "^#" + "#".join(s) + "#$" # ^$ to avoid to check out boundary index
        n = len(mod_s)
        palin = [0] * n
        suma = 0
        center = 1
        r_boundary = 1

        for i in range(1, n-1):
            
            mirror = 2 * center - i  # mirror of i around center 

            if i < r_boundary: #lookup back
                palin[i] = min(r_boundary - i, palin[mirror])


            # Expan around i    
            while mod_s[ i - (1 + palin[i])] == mod_s[i + (1 + palin[i])]:

                palin[i]+=1
            
            # suma += (palin[i] +1)//2 To get all palindromes

            # Update center
            if i + palin[i] > r_boundary:

                center = i
                r_boundary = i + palin[i]
        
        return suma

s = "abcbabcdd"

res = Solution().palindrome_substring(s)

