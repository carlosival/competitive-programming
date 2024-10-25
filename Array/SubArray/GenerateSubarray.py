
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

    def _subacrossmiddle(self, arr, mid, left, right):
            for i in range(left, mid + 1):
                for j in range(mid + 1, right + 1):
                    
                        subarray = arr[i:j+1]
                        
                        print(subarray)
    
    def _sub_div_conquer_helper(self,arr,low,high):
         
        if low == high:
            print([arr[low]])
            return
        
        mid = (high + low)//2


        self._sub_div_conquer_helper(arr,low,mid)
        self._sub_div_conquer_helper(arr,mid+1,high)
        self._subacrossmiddle(arr,mid,low,high)





    def print_subarrays_div_conquer(self):
         
        self._sub_div_conquer_helper(self.arr,0,len(self.arr)-1)
         
          
        
        



sub = SubArray([1,2,3,4,5])
sub.print_subarrays()
print("------------------")
sub.print_subarrays_n_windows()
print("------------------")
sub.print_subarrays_div_conquer()

