from typing import List

class Solution:

    def reverse(self, i:int, j:int, nums:List[int])-> None:

        while i < j:
            #swap
            nums[i], nums[j] = nums[j], nums[i]
            i+=1
            j-=1


    
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        remainder = k % len(nums)

        self.reverse(0,len(nums)-1,nums)
        self.reverse(0,remainder-1,nums)
        self.reverse(remainder,len(nums)-1,nums)



nums = [1,2,3,4]
k = 2

sol = Solution()
sol.rotate(nums,k)

print(nums)