class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
    
        s_len = len(s)
        t_len = len(t)

        if s_len != t_len:
            return False 

        s_map_t = {}
        t_is_mapped_by_s = {} 

        for i in range(s_len):
            s_char = s[i]
            t_char = t[i]
            
            if s_char in s_map_t  and s_map_t[s_char] != t_char:
                return False
            if t_char in t_is_mapped_by_s and t_is_mapped_by_s[t_char] != s_char:
                return False
            
            s_map_t[s_char] = t_char
            t_is_mapped_by_s[t_char] = s_char

        
        return True

s = "xeag"
t = "zazg"

sol = Solution()
res = sol.isIsomorphic(s,t)
print(res)