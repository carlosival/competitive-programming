class Solution:
    def twoSumHelper(self,arr,low,high,target):
        if high == low:
            return [-1,-1]

        sumation = arr[low] + arr[high] 

        if sumation == target:
            return [low+1,high+1]

        if sumation > target:  
            return self.twoSumHelper(arr,low,high-1,target)

        return self.twoSumHelper(arr,low+1,high,target)
    
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        return self.twoSumHelper( numbers, 0, len(numbers)-1, target)