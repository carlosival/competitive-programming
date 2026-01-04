from typing import List

class Solution:
    def countPairsFailtestCase122(self, nums: List[int], k: int) -> int: #Dont Work
        
        n = len(nums)
        map_modk = {}
        map_no_modk = {}
        count = 0
        
        for idx in range(n):
            
            num = nums[idx]
            idx_is_modk = idx%k == 0

            if  idx_is_modk:

                if num in map_no_modk:
                    count+=  map_no_modk[num] 
                if num in map_modk:
                    count+=  map_modk[num]
            else:

                if num in map_modk:
                    count+=map_modk[num] 


            if idx_is_modk:
                if num in map_modk:
                    map_modk[num]+=1
                else: 
                    map_modk[num]=1   

            else:
                if num in map_no_modk:
                    map_no_modk[num]+=1
                else: 
                    map_no_modk[num]=1  

        return count
    

    def countPairs(self, nums: List[int], k: int) -> int:

        map_index = {}
        count = 0
        n = len(nums)

        for i in range(n): 
            num = nums[i] 
            if num in map_index:
                for idx in  map_index[num]:
                    if (i * idx) % k == 0:
                        count+=1   
                map_index[num].append(i)        
            else:
                map_index[num] = []
                map_index[num].append(i)

        return count        


        

nums = [10,2,3,4,9,6,3,10,3,6,3,9,1] # Expected 8
k = 4

sol = Solution()
res = sol.countPairs(nums,k)
print(res)