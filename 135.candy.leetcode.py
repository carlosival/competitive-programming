from typing import List

class Solution:
    def candy(self, ratings: List[int]) -> int:

        n = len(ratings)

        candys = [1] * n


        for i in range(1,n):
            if ratings[i] > ratings[i-1]:
               candys[i] = candys[i-1] +1

        for i in range(n-2,-1,-1):
            if  ratings[i] > ratings[i+1]:
                candys[i] = max(candys[i], candys[i+1]+1)

        suma = 0

        for val in candys:
            suma+= val           

        return suma    