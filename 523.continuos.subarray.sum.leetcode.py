from typing import List

class Solution:


    def checkacrossmiddle(self, prefix, mid, left, right, k):
            for i in range(left, mid + 1):
                for j in range(mid + 1, right + 1):
                        if ( prefix[j] - prefix[i-1] )% k == 0 and j-i >= 1:
                             return True
            return False


    # Divide an conquer aproach
    def checkSubArrayDivandConquer(self,arr,low,high,k,prefix):

        if high == low :
            return False
        
        if high - low == 1:

            return (arr[low] + arr[high]) % k == 0
        

        middle = (high + low) // 2

        
        left = self.checkSubArrayDivandConquer(arr,low,middle,k,prefix)
        right = self.checkSubArrayDivandConquer(arr,middle+1,high,k,prefix)
        center = self.checkacrossmiddle(prefix,middle,low,high,k)
        
        return center or left or right



    def checkSubarraySumDIVandConquerTLE(self, nums: List[int], k: int) -> bool:
        n = len(nums)    
        prefix = [0] * (n + 1)
        prefix[-1] = 0
    
        for idx in range(n):
            prefix[idx] = prefix[idx-1] + nums[idx]

        return self.checkSubArrayDivandConquer(nums,0,n-1,k,prefix)
    
    """ Prefix + HashMap aproach """

    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        n = len(nums)    
        prefix = [0] * (n + 1)
        prefix[-1] = 0
        prefixModHash = {}

        for idx in range(n):
            prefix[idx] = (prefix[idx-1] + nums[idx])% k

            if prefix[idx] in prefixModHash:
                # ensures that the size of subarray is at least 2
                if idx - prefixModHash[prefix[idx]] > 1:
                    return True
            else:
                # mark the value of prefix_mod with the current index.
                prefixModHash[prefix[idx]] = idx

        return False
    

nums = [23,2,4,6,7]
k = 6

sol = Solution()
res = sol.checkSubarraySum(nums,k)
print(res)