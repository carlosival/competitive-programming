from typing import List

class Solution:
    def maximumLength(self, nums: List[int]) -> int:

        prev = (0,0,1,0) #(par,impar,alternative, prev_number)

        for i in range(len(nums)-1,-1,-1):
            num = nums[i]
            prev = ((int(num%2==0) + prev[0]), (int(num%2!=0) + prev[1]), ((int((num + prev[3]) % 2 != 0 and prev[3] > 0)) + prev[2]), num )



        return max(prev[0], prev[1], prev[2])
    

nums = [1,2,1,1,2,1,2]

res = Solution().maximumLength(nums)

print(res)