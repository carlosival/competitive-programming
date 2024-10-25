from typing import List

class Solution:
    def nextGreaterElementNaive(self, nums1: List[int], nums2: List[int]) -> List[int]:

        res = []
        next_greater = [0] * len(nums2)    
        
        for idx, num in enumerate(nums2):
            j =  idx
            while j < len(nums2) and nums2[j] <= num:
                j+=1
            if j < len(nums2):
                next_greater[idx] = nums2[j]
            else:
                next_greater[idx] = -1     


        for num in nums1:
            idx = 0
            while idx < len(nums2) and nums2[idx] != num:
                idx+=1

            res.append(next_greater[idx])  

        return  res 

    def monoStackNextGreaterError(self,nums:List[int])-> List[int]:

        nextgreater = [0] * len(nums)

        stack = []

        for idx in range(len(nums)-1, -1 ,-1):
            num = nums[idx]
            if len(stack) == 0:
                nextgreater[idx] = -1
            elif  nums[stack[-1]] >= num:
                nextgreater[idx] = stack[-1] 
            else:
                #nextgreater[idx] =  nextgreater[idx+1]   
                # put another way 
                nextgreater[idx] =  nextgreater[stack[-1]] 

            while len(stack) > 0 and nums[stack[-1]] >= num:

                stack.pop()

            stack.append(idx)
        
        
        return nextgreater 


    def monoStackNextGreater(self,nums:List[int])-> List[int]:

                n = len(nums)
                result = [-1] * n
                stack = []
                
                for i in range(n - 1, -1, -1):
                    while stack and stack[-1] <= nums[i]:
                        stack.pop()
                    if stack:
                        result[i] = stack[-1]
                    stack.append(i)
                
                return result
            
            
              

    
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:

        res = [0] * len(nums1)

        next_greater = self.monoStackNextGreater(nums2)

        map_indexes = {}

        for idx, num in enumerate(nums2):
            map_indexes[num] = idx

        for idx, num in enumerate(nums1):
            pos = next_greater[map_indexes[num]]
            res[idx] = nums2[pos] if pos != -1 else pos

        return res




nums1 = [137,59,92,122,52,131,79,236,94,171,141,86,169,199,248,120,196,168,77,71,5,198,215,230,176,87,189,206,115,76,13,216,197,26,183,54,250,27,109,140,147,25,96,105,30,207,241,8,217,40,0,35,221,191,83,132,9,144,12,91,175,65,170,149,174,82,102,167,62,70,44,143,10,153,160,142,188,81,146,212,15,162,103,163,123,48,245,116,192,14,211,126,63,180,88,155,224,148,134,158,119,165,130,112,166,93,125,1,11,208,150,100,106,194,124,2,184,75,113,104,18,210,202,111,84,223,173,238,41,33,154,47,244,232,249,60,164,227,253,56,157,99,179,6,203,110,127,152,252,55,185,73,67,219,22,156,118,234,37,193,90,187,181,23,220,72,255,58,204,7,107,239,42,139,159,95,45,242,145,172,209,121,24,21,218,246,49,46,243,178,64,161,117,20,214,17,114,69,182,85,229,32,129,29,226,136,39,36,233,43,240,254,57,251,78,51,195,98,205,108,61,66,16,213,19,68,237,190,3,200,133,80,177,97,74,138,38,235,135,186,89,201,4,101,151,31,228,231,34,225,28,222,128,53,50,247]
nums2 = [137,59,92,122,52,131,79,236,94,171,141,86,169,199,248,120,196,168,77,71,5,198,215,230,176,87,189,206,115,76,13,216,197,26,183,54,250,27,109,140,147,25,96,105,30,207,241,8,217,40,0,35,221,191,83,132,9,144,12,91,175,65,170,149,174,82,102,167,62,70,44,143,10,153,160,142,188,81,146,212,15,162,103,163,123,48,245,116,192,14,211,126,63,180,88,155,224,148,134,158,119,165,130,112,166,93,125,1,11,208,150,100,106,194,124,2,184,75,113,104,18,210,202,111,84,223,173,238,41,33,154,47,244,232,249,60,164,227,253,56,157,99,179,6,203,110,127,152,252,55,185,73,67,219,22,156,118,234,37,193,90,187,181,23,220,72,255,58,204,7,107,239,42,139,159,95,45,242,145,172,209,121,24,21,218,246,49,46,243,178,64,161,117,20,214,17,114,69,182,85,229,32,129,29,226,136,39,36,233,43,240,254,57,251,78,51,195,98,205,108,61,66,16,213,19,68,237,190,3,200,133,80,177,97,74,138,38,235,135,186,89,201,4,101,151,31,228,231,34,225,28,222,128,53,50,247]  

sol = Solution()

res = sol.monoStackNextGreater(nums2)
res = sol.nextGreaterElement(nums1,nums2)
#print(res)

