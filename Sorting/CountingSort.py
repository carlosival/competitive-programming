class CountingSort:

    def counting_sort(self,arr, k):

        n = len(arr)

        count_arr = [0] * (k+1)
        output_arr = [0] * n
        
        # Counting part
        for i in range(n):
            count_arr[arr[i]]+=1

        # Sorted Output Array
        idx_out = 0
        for i in range(k):
            if count_arr[i] != 0:
                cant = count_arr[i]
                j = idx_out
                for o in range(j,j+cant):
                    output_arr[o] = i
                
                idx_out+= cant

        return output_arr
    

k = 6
arr = [1,2,3,4,1,2,3,4]

sol = CountingSort()
res = sol.counting_sort(arr,k)