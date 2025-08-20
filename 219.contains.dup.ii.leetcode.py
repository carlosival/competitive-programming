import math

class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        map_num = {}

        for i in range(len(nums)):

            if nums[i] not in map_num:
                map_num[nums[i]] = i
            elif abs( map_num[nums[i]] - i) <= k:
                return True
            else:
                map_num[nums[i]] = i

        return False 