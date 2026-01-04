from typing import List

class ZArray:

    def naive_z_array(self, s:str):

        n = len(s)
        z = [0] * n

        for i in range(1,n):
            j = 0
            k = i
            while j < n and k < n and s[j] == s[k]:
                z[i]+=1
                j+=1
                k+=1
        return z

    def z_array(self, s:str) -> List[int]:
        n = len(s)
        z = [0] * n    # track Longest substring of s starting at k that is also a prefix
        
        # Z Box Track rightmost substrig that is also a prefix
        left = 0 
        right = 0

        for i in range(1,n):

            z[i] = min( right - i + 1, z[ i - left])
            
            while i + z[i] < n and s[i + z[i]] == s[z[i]]:

                left = i
                right = z[i]
                z[i]+=1

        return z