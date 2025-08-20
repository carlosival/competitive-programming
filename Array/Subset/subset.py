from typing import List

class Solution:



    def subset_helper(self,nums,tmpList,start,res):

        res.append(tmpList[:])

        for i in range(start, len(nums)):
            tmpList.append(nums[i])
            self.subset_helper(nums, tmpList, i + 1, res)
            tmpList.pop()

    def subsets(self, nums: List[int]) -> List[List[int]]:

        res = []
        
        self.subset_helper(nums,[],0,res)

        return res
    

nums = [1,2,3]

sol = Solution()
res = sol.subsets(nums)
print(res)