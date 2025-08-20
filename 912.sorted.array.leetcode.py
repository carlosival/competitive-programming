from typing import List

class Solution:
    
    def countingSort(self, arr, exp):
        n = len(arr)
        output = []
        count = [[] for _ in range(10)]  # taken 10 as decimal base

        # Put number in each position
        for i in range(n):
            index = arr[i] // exp
            digit = index % 10
            count[digit].append(arr[i])

        # add number to output array
        for i in range(len(count)):
            output.extend(count[i])
        
        return  output 

    
    def radixSort(self, arr):
            if len(arr) == 0:
                return []
            max_num = max(arr)
            exp = 1
            while max_num // exp > 0:
                arr = self.countingSort(arr, exp)
                exp *= 10
        
            return arr

    
    def sortArray(self, nums: List[int]) -> List[int]:

        positive  = [x for x in nums if x >= 0]
        negative = [abs(x) for x in nums if x < 0]

        if len(negative) > 0:
            order_negative = self.radixSort(negative)
            back_negative = list(map(lambda x: x*-1, order_negative))
            back_negative.reverse()
            # Combina las dos listas
            return back_negative + self.radixSort(positive)
        


        return self.radixSort(positive)
    

nums = [-1,2,-8,-10]

sol = Solution()
res =sol.sortArray(nums)

print(res)