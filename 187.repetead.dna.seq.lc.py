from typing import List

class Solution:


    def findRepeatedDnaSequencesGPT(self, s: str) -> List[str]:
        n = len(s)
        
        if n <= 10:
            return []

        res = []
        base = 4
        h = 4 ** 9
        map_seq = {}
        seq_hash = 0
        char_to_int = {'A': 0, 'C': 1, 'G': 2, 'T': 3}

        # Initialize hash for the first sequence
        for i in range(10):
            seq_hash = base * seq_hash + char_to_int[s[i]]

        map_seq[seq_hash] = 1

        # Rolling hash calculation
        for i in range(1, n - 10 + 1):
            seq_hash = ((seq_hash - char_to_int[s[i - 1]] * h) * base +
                        char_to_int[s[i + 9]])

            if seq_hash in map_seq:
                map_seq[seq_hash] += 1
                if map_seq[seq_hash] == 2:
                    res.append(s[i:i + 10])
            else:
                map_seq[seq_hash] = 1

        return res


    def findRepeatedDnaSequences(self, s: str) -> List[str]:

        n = len(s)
        
        if n <= 10:
            return []

        res = []
        base = 4
        h = 4**9

        map_seq = {}
        seq_hash = 0

        char_map = { 'A':0, 'C':1, 'G':2, 'T':3}
        
        for i in range(10):

            seq_hash =  base * seq_hash + char_map[s[i]]
     
        
        for i in range(n - 10 + 1):

            if seq_hash in map_seq:
                    if map_seq[seq_hash] == 1:
                        res.append(s[i : i+10])
            else:
                map_seq[seq_hash] = 0
            
            map_seq[seq_hash]+= 1

            #Rolling HASH
            if i + 10 < n:
                seq_hash = (seq_hash - char_map[s[i]] * h) * base + char_map[s[i + 10]]


        return res
    


    def findRepeatedDnaSequencesBitWise(self, s: str) -> List[str]:

        n = len(s)
        
        if n <= 10:
            return []

        res = []
        mask = (1 << 18) - 1
        map_seq = {}
        seq_hash = 0

        char_map = { 'A':0, 'C':1, 'G':2, 'T':3}
        
        zeros = 20

        for i in range(10):
            zeros -=2
            seq_hash =  seq_hash | (char_map[s[i]] << zeros)
     
        map_seq[seq_hash] = 1


        for i in range(10, n):
            
            # Rolling    
            seq_hash = ((seq_hash & mask) << 2) | char_map[s[i]]
 
            if seq_hash in map_seq:
                    if map_seq[seq_hash] == 1:
                        res.append(s[i - 9  : i + 1])
            else:
                map_seq[seq_hash] = 0
            
            map_seq[seq_hash] += 1


        return res


s1 = "AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"

s = "TTTTTTTTTTTTTTTTTTTT"

sol =Solution()

res = sol.findRepeatedDnaSequencesBitWise(s1)
print(res)



