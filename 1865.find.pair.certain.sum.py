from typing import List
from collections import defaultdict

class FindSumPairs:

    def __init__(self, nums1: List[int], nums2: List[int]):
        self.hashMap = defaultdict(list)
        self.nums1 = nums1
        self.nums2 = nums2  
        
        for i in range(len(nums1)):
            self.hashMap[self.nums1[i]].append(i)
          

    def add(self, index: int, val: int) -> None:
        self.nums2[index]+= val
        

    def count(self, tot: int) -> int:
        cnt = 0
        for j in range(len(self.nums2)):
            key = tot - self.nums2[j]
            if key in self.hashMap:
                cnt += len(self.hashMap[key])

        return cnt   