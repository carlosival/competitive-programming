
class SubArray:

    def __init__(self, arr):
        self.arr = arr
        

    def print_subarrays(self):
    
        for i in range(len(self.arr)):
            buffer = [] # to pick every sub array and print
            for j in range(i,len(self.arr)):
                buffer.append(self.arr[j])
                print(buffer)  

    def print_subarrays_n_windows(self):

        n = len(self.arr)

        for w in range(n):
            i = 0
            j = 0
            
            while j < len(self.arr):

                    if j - i == w: # Windows Full
                        print(self.arr[i:j+1])
                        j+=1
                        i+=1    
                    else:
                        j+=1

    def print_subarrays_(self):
        print("")


sub = SubArray([1,2,3,4,5])
sub.print_subarrays()
print("------------------")
sub.print_subarrays_n_windows()
print("------------------")

