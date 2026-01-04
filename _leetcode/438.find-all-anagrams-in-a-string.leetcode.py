from collections import Counter
from typing import List


class Solution:
    # Time Limit Exceeded
    def findAnagramsTLE(self, s: str, p: str) -> List[int]:

        p_counts = Counter(p)
        start = []
        start_idx = 0
        i = 0
        j = 0
        size = len(p)
        letter_track = dict.fromkeys(p, 0)
        count_track_total = 0
        while i < len(s):
            letter = s[i]
            if letter in p_counts:
                if letter_track[letter] < p_counts[letter]:
                    letter_track[letter]+=1
                    if count_track_total == 0:
                        start_idx = i
                    count_track_total+=1
                    if count_track_total == size:
                        start.append(start_idx)
                    i+=1
                else:
                    count_track_total = 0
                    letter_track = dict.fromkeys(p, 0)
                    i=j+1
                    j = i
            else:
                
                i=j+1
                j = i
                count_track_total = 0
                letter_track = dict.fromkeys(p, 0)


            
        return start


    #Optimizations Time Limit Exceeded backtrack to init again is fatal
    def findAnagramsGetRideofmap(self, s: str, p: str) -> List[int]:

        bucket = []

        p_counts = [0] * 27
        for c in p:
            p_counts[ord(c) - ord('a')]+=1
        
        windows_size = len(p)    
        
        track_windw_count = [0] * 27
        windows_size_track = 0
        
        i = 0
        
        
        while i < len(s):
            
            char = s[i]
            key = ord(char) - ord('a')

            track_windw_count[key]+=1


            if track_windw_count[key] <= p_counts[key]:
                windows_size_track +=1
                if windows_size_track == windows_size:
                    bucket.append(i+1-windows_size)
                    for idx,_ in enumerate(track_windw_count):  # Clean track record this constant time operation
                        track_windw_count[idx] = 0

                    i = i - windows_size_track + 2
                    windows_size_track = 0
                    
                else:    
                    i+=1            

            else:
                track_windw_count[key]-=1
                if track_windw_count[key] > 0:
                    # need to track index of repet key to start from there
                    j = i-1
                    while j > 0 and s[j] != s[i]:
                        j-=1
                    i = j+1  
                         
                else:
                    i+=1

                for idx,_ in enumerate(track_windw_count):  # Clean track record this constant time operation
                        track_windw_count[idx] = 0  
                windows_size_track = 0

        return bucket
                

    def findAnagrams(self, s: str, p: str) -> List[int]:

        def map_equal(m1,m2)->bool:
            for  idx, num in enumerate(m1):
                if m1[idx] != m2[idx]:
                    return False
            return True

        bucket = []

        p_counts = [0] * 27
        track_count = [0] * 27

        for c in p:
            p_counts[ord(c) - ord('a')]+=1

        windows_size = len(p)    
        i = 0
        j = 0

        while  j < len(s):
            char = s[j]
            
            key = ord(char) - ord('a')
            track_count[key]+=1      
            
            if j+1-i ==  windows_size:

                if map_equal(p_counts,track_count):
                    bucket.append(i)

                track_count[(ord(s[i]) - ord('a'))] -= 1
                i+=1

            j+=1
        

        return bucket

    def findAnagramsBitMaskProblemKeepTrackDuplicates(self, s: str, p: str) -> List[int]:

           
        bucket = []

        p_counts_bitmask = 0
        s_counts_bitmask = 0

        for c in p:
           p_counts_bitmask = p_counts_bitmask ^ (1 << (ord(c) - ord('a')))

        windows_size = len(p)    
        i = 0
        j = 0

        while  j < len(s):
            char = s[j]
            
            key = ord(char) - ord('a')
            s_counts_bitmask = s_counts_bitmask ^ (1 << (key))     
            
            if j+1-i ==  windows_size:

                if p_counts_bitmask == s_counts_bitmask:
                    # really make sure checking char to char
                    bucket.append(i)

                s_counts_bitmask = s_counts_bitmask ^ (1 <<  (ord(s[i]) - ord('a')))  # flip a bit

                i+=1

            j+=1
        

        return bucket


s = "aa" 
s1 = "cbaebabacd"
p = "bb"

sol = Solution()

res = sol.findAnagramsBitMask(s,p) # expected [3,4,6]
print(res)