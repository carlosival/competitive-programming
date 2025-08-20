
""" 
Kernighan's algorithm (log(n)) n: cant of bits set of number. Faster in avg to check every bit
The key operation, n & (n - 1), works because subtracting 1 from a number 
flips all the bits after the rightmost set bit (including the set bit itself). 
When performing a bitwise AND with the original number, it effectively removes that set bit. 

"""

def countOnes(num):

    count = 0
    n = num
    
    while n > 0:
        n = n & (n-1)
        count+=1

    return count


print(countOnes(99))