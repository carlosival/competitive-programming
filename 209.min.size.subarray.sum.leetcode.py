import math
from typing import List
class Solution:

    def minSubArrayAcrossMiddleTLE(self, arr:List[int], left, right, target)-> int:

        if left == right:
            return 1 if arr[left] >= target else math.inf

        middle = (left + right) // 2
        
        sum_left = 0
        sum_right = 0
        min_length = math.inf

        # Expand to the left from midle+ 1
        mdtoleft = right
        while mdtoleft >= left:
            sum_left += arr[mdtoleft]
            if sum_left >= target:
                min_length = min(min_length, right - mdtoleft + 1)
            mdtoleft -= 1

        # Expand to the right from middle to right
        mdtoright = left
        while mdtoright <= right:
            sum_right += arr[mdtoright]
            if sum_right >= target:
                min_length = min(min_length, mdtoright + 1)
            mdtoright += 1

        # Combine left and right starting from middle
        subsum = arr[middle]
        size_sum = 1
        sum_left = 0
        sum_right = 0
        ptrl = middle - 1
        ptrr = middle + 1

        while ptrl > -1 or ptrr <= right: 
            tpr = 0
            tpl = 0
            if ptrr <= right:
                
                if arr[ptrr] + subsum >= target:
                    min_length = min(min_length, size_sum + 1)

                tpr = arr[ptrr]    

            if ptrl > -1:
                
                if arr[ptrl] + subsum >= target:
                    min_length = min(min_length, size_sum + 1)
                tpl = arr[ptrl]

            subsum = tpl  + tpr + subsum
            size_sum = size_sum + 2 if ptrr <= right and ptrl > -1 else size_sum + 1
            if subsum >= target:
                min_length = min(min_length, size_sum)
            
            ptrl-=1 
            ptrr+=1   

        return min_length    
    
    
    
    def minSubArrayLenHelper(self,arr,left,right,target):

        if left == right:
            if arr[left] >= target:
                return right - left + 1
            else: 
                return math.inf 

        middle = (left +right) //2 

        left_min = self.minSubArrayLenHelper(arr,left,middle,target)
        
        right_min = self.minSubArrayLenHelper(arr,middle+1,right,target)
        
        across_min = self.minSubArrayAcrossMiddle(arr,left,right,target)
        

        return min(left_min,right_min,across_min)

    
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
            
            if nums[0] >= target:
                return 1
            n = len(nums)

            # Prefix Sum
            for i in range(1,n):
                if nums[i] >= target:
                    return 1
                nums[i] += nums[i-1]

            if nums[-1] < target:
                return 0
            


            sub_len = n

            left = 0
            right = 1


            while left < right and right < n:
                if left - 1 == -1:
                    sum_sub = nums[right]
                else:
                    sum_sub = nums[right] - nums[left-1]   
                
                curr_len_sub = right - left + 1
                
                if sum_sub < target:
                    right +=1 
                else:
                    sub_len = min(sub_len, curr_len_sub)
                    left +=1 



            return sub_len




        

sol = Solution()
target = 6
nums = [10,2,3]




res1 = sol.minSubArrayLen(target,nums)
print(res1)
