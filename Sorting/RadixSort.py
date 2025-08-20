class RadixSort:
    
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

    def countingSortAi(self, arr, exp):
        n = len(arr)
        output = [0] * n
        count = [0] * 10 # taken 10 as decimal base

        # Count digit in each position
        for i in range(n):
            index = arr[i] // exp
            digit = index % 10
            count[digit] += 1
        
        # No entiendo como se distribuyen las posiciones
        for i in range(1, 10):
            count[i] += count[i - 1]
        
        # No entiendo
        i = n - 1
        while i >= 0:
            index = arr[i] // exp
            output[count[index % 10] - 1] = arr[i]
            count[index % 10] -= 1
            i -= 1

        for i in range(n):
            arr[i] = output[i]

    
    def radixSort(self, arr):
        max_num = max(arr)
        
        exp = 1
        while max_num // exp > 0:
            arr = self.countingSort(arr, exp)
            exp *= 10

        return arr

arr = [1012,5221,2212,3234,4753,3417,1532,1020]
arr1 = [53,89,150,36,633,233]
arr2 = [3,-1]

sol = RadixSort()

res = sol.radixSort(arr2)