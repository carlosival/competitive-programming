from typing import List

class Solution:
    def rankTeams(self, votes: List[str]) -> str:

        voters = len(votes)
        options = len(votes[0])
        res = ""

        rank = [ [0 for _ in range (26)] for _ in  range(options) ]

        for voter in range(voters):

            for pos, char_opt in enumerate(votes[voter]):

                rank[pos][ ord(char_opt) - ord('A')] += 1

        # build final positions
        already = [False] * 26
        for idx in range(options):
           
            pos = 0    
            maxi = rank[idx][0]

            for id_char, val in enumerate(rank[idx]):

                if val > maxi and not already[id_char]:
                    maxi = rank[idx][id_char]
                    pos = id_char
            
            res+= chr(ord('A') + pos)
            already [pos] = True

        return res

votes1 = ["ABC","ACB","ABC","ACB","ACB"]   
votes2 = ["ZMNAGUEDSJYLBOPHRQICWFXTVK"] 
votes = ["WXYZ","XYZW"]
sol = Solution()

res = sol.rankTeams(votes)
print(res)