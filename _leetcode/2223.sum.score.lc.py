class Solution:
 
    def sumScores(self, s: str) -> int:

        n = len(s)
        z = [0] * n    # track Longest substring of s starting at k that is also a prefix
        acc = n
        
        # Z Box Track rightmost substrig that is also a prefix
        left = 0 
        right = 0

        for i in range(1, n):
            
            # or z[i] = max(0, min(right - i, z[i - left]))
            
            if i < right:    
                z[i] = min(right - i, z[i - left])
            
            while i + z[i] < n and s[z[i]] == s[i + z[i]]:

                z[i]+=1

            if i + z[i] > right:
                left = i
                right = i + z[i]

            acc += z[i]

        return acc

s = "azbazbzaz"

sol = Solution().sumScores(s)
print(sol)