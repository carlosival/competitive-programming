import math
from typing import List

class BinaryIndexTree:

        def __init__(self, arr):
                
                self.tree = [0] * (len(arr) + 1)

                self._build(arr)

        def _build(self, arr):

            # Copy array    
            for i in range(1,len(self.tree)):
                   self.tree[i] = arr[i-1]

            for i in range(1, len(self.tree)):

                   desc = i + (i & -i)

                   if desc < len(self.tree):
                          self.tree[desc] += self.tree[i]     
        
        def _prefix_sum(self, i):
               
                suma = 0

                while i > 0:
                      
                        suma += self.tree[i]
                        i-= i &-i # Extract LBS and rest to i

                return suma
        
        def query(self, i, j):
                
                return self._prefix_sum(j) - self._prefix_sum(i-1)

        def update(self, i, delta):
               
                while i < len(self.tree):
                      
                        self.tree[i] += delta
                        i += i & -i # Extract the Lowest Bit Set (LBS) and rest to himself

class NumArray:

    def __init__(self, nums: List[int]):
        self.nums = nums[:]
        self.bit = BinaryIndexTree(nums)
        print(self.bit.tree)
    def update(self, index: int, val: int) -> None:
        delta = val - self.nums[index]   # correct delta
        self.nums[index] = val
        self.bit.update(index+1,delta)
        return 

    def sumRange(self, left: int, right: int) -> int:
        return self.bit.query(left+1, right+1)
               

numArray = NumArray([1, 3, 5])
print(numArray.sumRange(0, 2)) # return 1 + 3 + 5 = 9
numArray.update(1, 2) # nums = [1, 2, 5]
print(numArray.sumRange(0, 2)) # return 1 + 2 + 5 = 8