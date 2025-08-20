from typing import List
class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:

        position = [-1,-1]

        left = 0
        right = len(nums) -1

        while left <= right:

            mid = (left + right) // 2     

            if nums[mid] == target:
                position = [mid,mid]
                # look for right most target
                left_r = mid
                right_r = right
               
                while left_r <= right_r:
                    mid_r = (left_r + right_r) // 2
                    if nums[mid_r] == target:
                        position[1] = mid_r
                        left_r = mid_r + 1
                    else: 
                        right_r = mid_r - 1   

                # look for left most target
                left_l = left
                right_l = mid

                while left_l <= right_l:

                    mid_l = (left_l + right_l) // 2

                    if nums[mid_l] == target:
                        position[0] = mid_l
                        right_l = mid_l - 1
                    else: 
                        left_l = mid_l + 1 
       
                return position
            
            elif nums[mid] < target:

                left = mid +1
            else:
                right = mid -1        



        return position


nums = [5,7,7,8,8,10]
target = 8

sol = Solution()
res = sol.searchRange(nums,target)