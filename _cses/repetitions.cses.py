import sys
import math

class Solution:

    def repetition(self, seq):

        max_seq = 0
        prev = "Z"
        tmp_cnt = 0
        for i in range(len(seq)):

            if seq[i] == prev:
                tmp_cnt+=1
            else:
                prev = seq[i]
                tmp_cnt = 1

            max_seq = max(max_seq, tmp_cnt)

        return max_seq
                



sequence = sys.stdin.readline()
sol = Solution()
res = sol.repetition(sequence)

print(res)