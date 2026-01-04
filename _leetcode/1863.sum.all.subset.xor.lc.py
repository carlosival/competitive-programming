from typing import List

class Solution:

    def totalsubset(self,idx,arr,total):

        if idx >= len(arr):
            return total
        
        acc_subset = total

        for i in range(idx, len(arr)):

            
            
            acc_subset +=  self.totalsubset(idx+1,arr, total+arr[i])

        return acc_subset       

    def subsetXORSum(self, nums: List[int]) -> int:

        return self.totalsubset(0, nums)
    

arr = [1,3,5]

sol = Solution()

res = sol.subsetXORSum(arr)

print(res)