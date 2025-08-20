class InsertionSort:

        def insertsort(self, arr):
                

                for i in range(len(arr)):
                        j = i     
                        while j > 0 and arr[j] < arr[j-1]:
                                # swap
                                tmp = arr[j-1]
                                arr[j-1] = arr[j]
                                arr[j] = tmp

                                j-=1
                                 
arr = [1,2,3,4,1,2,3,4]

sol = InsertionSort()
res = sol.insertsort(arr)