class Solution:
    def canConstruct(self, s: str, k: int) -> bool:

        if k > len(s):
            return False    

        frec_arr = [0] * (ord('z') - ord('a') + 1)

        odd_frec = 0

        for chr in s:
            i = ord(chr) - ord('a')
            frec_arr[i]+=1 

            if frec_arr[i] % 2 != 0:
                odd_frec+=1
            else:
               odd_frec-=1 

        return odd_frec <= k
    
s = "annabelle"
k = 2

sol = Solution()
res = sol.canConstruct(s,k)
print(res)