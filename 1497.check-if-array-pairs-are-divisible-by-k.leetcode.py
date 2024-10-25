from typing import List

class Solution:
    def canArrange(self, arr: List[int], k: int) -> bool:
        map_remainder = {}
           
        for num  in arr:
            remainder = num % k
            if remainder not in  map_remainder:
                map_remainder[remainder] = 0
            
            map_remainder[(num%k)]+=1

        #Check special case when k = 2
        if k == 2:
            for key in map_remainder.keys():
                if map_remainder[key]%2 != 0:
                    return False
            return True        
        # Check key distinc of zero
        for key in map_remainder.keys():
            if key !=0:
                if (k - key) not in map_remainder or map_remainder[key] != map_remainder[(k - key)]:
                    return False
                            
        # Check zero have to be a even number

        if 0 in map_remainder and map_remainder[0]%2 != 0:
            return False

        return True



arr = [2,2,2,4]
k = 4

sol = Solution()
res  = sol.canArrange(arr,k)
print(res)

