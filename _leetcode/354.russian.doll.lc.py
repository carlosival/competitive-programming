from typing import List

class Solution:

    def biscet(self, envelopes, right, val):

            weight, heigth = val

            l = 0
            r = right

            while l < r:
                 
                mid = (r - l)//2 + l
                
                if envelopes[mid][0] < weight and envelopes[mid][1] < heigth:
                    l = mid

                else:
                    r = mid + 1

            if l == r: 
                return envelopes[l]

            return -1  


    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        
        n = len(envelopes)
        dp = [1] * n

        envelopes.sort(key = lambda x: x[0])

        for i in range(n):

            curr_env = envelopes[i]

            idx = self.bisect(envelopes, i, curr_env)

            if idx >= 0:

                dp[i] = dp[idx] + 1

        return max(dp)