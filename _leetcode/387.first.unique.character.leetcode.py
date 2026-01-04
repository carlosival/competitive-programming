class Solution:
    def firstUniqChar(self, s: str) -> int:

        bucket = [0 for _ in range(256)]

        for letter in s:
            print(letter)
            bucket[ord(letter)] +=1

        for idx, letter in enumerate(s):
            if bucket[ord(letter)] == 1:
                return idx

        return -1 