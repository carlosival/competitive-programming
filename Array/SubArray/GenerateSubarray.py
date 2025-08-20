
class SubArray:

    def __init__(self, arr):
        self.arr = arr

    # T(N²)
    def  printSubStringIterative(self, s):
         
         for i in range(len(s)):
                sub = "" 
                for j in range(i,len(s)):
                   sub+=s[j]
                   print(sub)
                   
           

    def printSubString(self, i, s, sub, seen):

        if i == len(s):
            
            return
        
        sub+=s[i]

        print(sub)

        if sub not in seen:
            print(sub)
            seen.add(sub)
        

        self.printSubString(i+1, s ,sub, seen)
        self.printSubString(i+1, s, "", seen)    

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

    
            for i in range(left, mid + 1):
                for j in range(mid + 1, right + 1):
                    
                        subarray = arr[i:j+1]
                        
                        print(subarray)
    
    
           
        



sub = SubArray([1,2,3,4,5])
sub.print_subarrays()
print("------------------")
sub.printSubString("abcd",set())
print("------------------")


