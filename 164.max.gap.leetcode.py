import math
from typing import List

class Solution:

    def countingSort(self, arr, exp):
        n = len(arr)
        output = []
        count = [[] for _ in range(10)]  # taken 10 as decimal base

        # Put number in each position
        for i in range(n):
            index = arr[i] // exp
            digit = index % 10
            count[digit].append(arr[i])

        # add number to output array
        for i in range(len(count)):
            output.extend(count[i])

        return output    

    def radixSort(self, arr):
        max_num = max(arr)
        
        exp = 1
        while max_num // exp > 0:
            arr = self.countingSort(arr, exp)
            exp *= 10

        return arr        

    def maximumGap(self, nums: List[int]) -> int:
        if len(nums) < 2:
            return 0
        arr = self.radixSort(nums)

        max_diff = 0

        for i in range(1,len(arr)):
            curr_dif =  arr[i] - arr[i-1] 
            max_diff = max(max_diff, curr_dif) 

        return max_diff
    

nums = [3,6,9,1]

sol = Solution()
sol.maximumGap(nums)