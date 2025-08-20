import sys
class Solution:

    def inc_arr(self,nums):


        count = 0
        prev = nums[0]
        
        for i in range(len(nums)):

            if nums[i] >= prev:

                prev = nums[i]
            else:
                count+= prev - nums[i]

        return count
    

line1 = sys.stdin.readline()
line2 = sys.stdin.readline()

n = int(line1)
nums = list(map(int, line2.split()))

sol = Solution()

res = sol.inc_arr(nums)

print(res)


