from typing import List



class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        triple = []
        sorted_num = sorted(nums)
    

        for idx, num in enumerate(sorted_num):
            target = num * -1
            i = idx +1
            j = len(sorted_num) -1
            while i < j:

                suma = sorted_num[i] + sorted_num[j]

                if suma > target:
                    j-=1
                elif suma < target:
                    i+=1
                else:
                    triple.append([sorted_num[i],sorted_num[j],num])
                    
                    break
    

nums = [-1,0,1,2,-1,-4]

sol = Solution()

sol.threeSum(nums)