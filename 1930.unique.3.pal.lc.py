class Solution:

    
    def countPalindromicSubsequence(self, s: str) -> int:

        optionsMap = {}
        cant = 0
        
        for i in range(len(s)):
            char = s[i]
            
            if char in optionsMap:

                if len(optionsMap[char]) == 1:
                    optionsMap[char].append(i)
                else:
                    optionsMap[char][-1] = i
            else:
                optionsMap[char]  = []
                optionsMap[char].append(i)

        for key in optionsMap.keys():
            if len(optionsMap[key]) > 1 and optionsMap[key][1]- optionsMap[key][0] > 1:
                unique = set()

                for i in range(optionsMap[key][0]+1, optionsMap[key][1]):
                    unique.add(s[i])

                cant += len(unique)


        return cant



s = "bbcbaba"
sol = Solution()
res = sol.countPalindromicSubsequence(s)
print(s)

