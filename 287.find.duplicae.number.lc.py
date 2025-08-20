from typing import List

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        n = len(nums)
        duplicate = 0    
        
        for i in range(32):
            
            bits_nums = 0
            bits_range = 0

            for j in range(n):

                bits_range += (j > 0 and ((((j) >> i) & 1) > 0))  
                bits_nums += int(((nums[j] >> i) & 1) > 0)

            if bits_nums > bits_range:
                duplicate |= (1 << i)  # Set i bit


        return duplicate
    

    def findDuplicateSlowFastOptimal(self, nums: List[int]) -> int:
        
        fast = nums[0]
        slow = nums[0]    
        
        fast = nums[nums[fast]]
        slow = nums[slow]

        while fast != slow:
            fast = nums[nums[fast]]
            slow = nums[slow]


        slow = nums[0]

        while slow != fast:

            fast = nums[fast]
            slow = nums[slow]

        return slow

nums = [3,1,3,4,2]

sol = Solution()
res = sol.findDuplicate(nums)

print(res)