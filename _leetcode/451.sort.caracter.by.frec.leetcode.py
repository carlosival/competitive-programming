import math
class Solution:
    def frequencySort(self, s: str) -> str:

        max_frec = 0
        char_map = [0] * 255 # Improve space for only lower and upper english letter
        # pick_max_frec
        for char in s:
            char_map[ord(char)]+=1
            max_frec = max(max_frec,char_map[ord(char)])

        bucket_frec = [ [] for _ in  range(max_frec+1)]

        #Pick char by frec
        for i in range(255):
            if char_map[i] > 0:
                bucket_frec[char_map[i]].append(chr(i))

        # Get charcet from max to low frec
        res = ""
        for i in range(len(bucket_frec)-1,-1,-1):
            for j in range(len(bucket_frec[i])):
                res+= bucket_frec[i][j] * i

        return res
    

s = "tree"

sol = Solution()
res = sol.frequencySort(s)
print(res)