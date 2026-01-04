import sys

class Solution:

    def missing(self, nums, n):

        xor = 0

        for i in range(1, n+1):

            xor^=i

        for num in nums:
            xor^=num

        return xor
    

line1 = sys.stdin.readline()
line2 = sys.stdin.readline()

n = int(line1)
nums = list(map(int, line2.split()))

sol = Solution()
res = sol.missing(nums, n)

print(res)