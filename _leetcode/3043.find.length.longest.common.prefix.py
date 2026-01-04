from typing import List
import math

class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:

        # Save all prefix to a map
        # check array2's prefix againts map

        limit = 8+1 # limit 10^8

        bucket = [set() for _ in range(limit)]

        for buck_pos in range(limit):

            factor10 = 10 ** buck_pos

            for number in arr1:

                prefix = number // factor10
                if prefix != 0:
                    digits = int(math.log10(prefix)) + 1
                    bucket[digits].add(prefix)



        lcp = 0

        for number in arr2:

            exp = 0
            stop = False

            while exp < limit  and not stop:

                factor10 = 10 ** exp
                prefix = number // factor10
                if prefix != 0:
                    digits = int(math.log10(prefix)) + 1
                    if prefix in bucket[digits]:
                        stop = True
                        lcp = max(lcp, digits) 

                exp+=1


        return lcp           

arr1 = [1,10,100]
arr2 = [1000]

sol = Solution()
res = sol.longestCommonPrefix(arr1,arr2)

print(res)