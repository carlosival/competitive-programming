from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        s1_counts = Counter(s1)

        i = 0
        j = 0
        size = len(s1)
        letter_track = dict.fromkeys(s1, 0)
        count_track_total = 0
        while i < len(s2) and  count_track_total < size:
            letter = s2[i]
            if s1_counts[letter]:
                if letter_track[letter] < s1_counts[letter]:
                    letter_track[letter]+=1
                    count_track_total+=1
                    i+=1
                else:
                    count_track_total = 0
                    letter_track = dict.fromkeys(s1, 0)
                    i=j+1
                    j = i
            else:
                i=j+1
                j = i
                count_track_total = 0
                letter_track = dict.fromkeys(s1, 0)


            
        return size == count_track_total
    

s1 = "adc"
s2 = "dcda"

sol = Solution()

res = sol.checkInclusion(s1,s2)
print(res)