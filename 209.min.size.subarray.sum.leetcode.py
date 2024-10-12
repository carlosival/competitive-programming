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

        val = self.minSubArrayLenHelper(nums, 0, len(nums)-1, target)

        return val if val != math.inf else 0 
        

sol = Solution()
target5 = 213
nums5 = [12,28,83,4,25,26,25,2,25,25,25,12]

target1 = 7
nums1 = [2,3,1,2,4,3]

target2 = 15
nums2= [1,2,3,4,5]

target3 = 11
nums3 = [1,1,1,1,1,1,1,1]

target4 = 4
nums4 = [1,4,4]

target6 = 697439
nums6 = [5334,6299,4199,9663,8945,3566,9509,3124,6026,6250,7475,5420,9201,9501,38,5897,4411,6638,9845,161,9563,8854,3731,5564,5331,4294,3275,1972,1521,2377,3701,6462,6778,187,9778,758,550,7510,6225,8691,3666,4622,9722,8011,7247,575,5431,4777,4032,8682,5888,8047,3562,9462,6501,7855,505,4675,6973,493,1374,3227,1244,7364,2298,3244,8627,5102,6375,8653,1820,3857,7195,7830,4461,7821,5037,2918,4279,2791,1500,9858,6915,5156,970,1471,5296,1688,578,7266,4182,1430,4985,5730,7941,3880,607,8776,1348,2974,1094,6733,5177,4975,5421,8190,8255,9112,8651,2797,335,8677,3754,893,1818,8479,5875,1695,8295,7993,7037,8546,7906,4102,7279,1407,2462,4425,2148,2925,3903,5447,5893,3534,3663,8307,8679,8474,1202,3474,2961,1149,7451,4279,7875,5692,6186,8109,7763,7798,2250,2969,7974,9781,7741,4914,5446,1861,8914,2544,5683,8952,6745,4870,1848,7887,6448,7873,128,3281,794,1965,7036,8094,1211,9450,6981,4244,2418,8610,8681,2402,2904,7712,3252,5029,3004,5526,6965,8866,2764,600,631,9075,2631,3411,2737,2328,652,494,6556,9391,4517,8934,8892,4561,9331,1386,4636,9627,5435,9272,110,413,9706,5470,5008,1706,7045,9648,7505,6968,7509,3120,7869,6776,6434,7994,5441,288,492,1617,3274,7019,5575,6664,6056,7069,1996,9581,3103,9266,2554,7471,4251,4320,4749,649,2617,3018,4332,415,2243,1924,69,5902,3602,2925,6542,345,4657,9034,8977,6799,8397,1187,3678,4921,6518,851,6941,6920,259,4503,2637,7438,3893,5042,8552,6661,5043,9555,9095,4123,142,1446,8047,6234,1199,8848,5656,1910,3430,2843,8043,9156,7838,2332,9634,2410,2958,3431,4270,1420,4227,7712,6648,1607,1575,3741,1493,7770,3018,5398,6215,8601,6244,7551,2587,2254,3607,1147,5184,9173,8680,8610,1597,1763,7914,3441,7006,1318,7044,7267,8206,9684,4814,9748,4497,2239]


""" resa1=sol.minSubArrayAcrossMiddle(nums1,0,len(nums1)-1,target1)
print(resa1) """

res2 = sol.minSubArrayLen(target2,nums2)
res1 = sol.minSubArrayLen(target1,nums1)
res3 = sol.minSubArrayLen(target3,nums3)
res4 = sol.minSubArrayLen(target4,nums4)
res5 = sol.minSubArrayLen(target5,nums5)
res6 = sol.minSubArrayLen(target6,nums6)
print(res1)
print(res2)
print(res3)
print(res4)
print(res5)
print(res6)