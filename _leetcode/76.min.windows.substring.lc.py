import math
class Solution:
    def minWindow(self, s: str, t: str) -> str:

        min_sub = math.inf
        min_left = -1
        min_right = -1
        match = 0
        conditions = 0

        map_substring = {}
        map_pattern = {}

        n = len(s)
        m = len(t)

        # Create hashmap

        for i in range(m):
            
            if t[i] not in map_substring:
                map_substring[t[i]] = 0
                map_pattern[t[i]] = 0

            map_substring[t[i]] += 1 
            conditions+= 1

        left = 0
        right = 0

        while left < n:

            while right < n and match < conditions:

        
                if s[right] in map_pattern: 
                   map_pattern[s[right]] += 1
                   if map_pattern[s[right]] <= map_substring[s[right]]:
                       match += 1
                       if match == conditions and min_sub > (right - left + 1):
                            
                            min_sub = right - left + 1
                            min_right = right + 1
                            min_left = left 

                right+=1

            left_before = left        

            while left <= right and match == conditions: 

                if min_sub > (right - left):
                    min_sub = right - left
                    min_right = right
                    min_left = left 

                if s[left] in map_pattern:
                   map_pattern[s[left]] -= 1 
                   if  map_pattern[s[left]] < map_substring[s[left]]:
                       match -= 1           

                left+=1

            if left == left_before: # Improve of left+=1 directly go for right beacuse find a lowest windows is imposible
                left = right

        return  s[min_left:min_right]  



s = "aa"
t = "aa"

sol = Solution()
res = sol.minWindow(s,t)
print(res)