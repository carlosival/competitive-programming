class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:

        bit_map = 0
        broken = False
        cnt = 0
        text+= " "
        for w in brokenLetters:
            bit_map =  bit_map | (1 << (ord(w) - ord('a')))

        for w in text:

            if w == " ":
                if not broken:
                    cnt+=1
                else:
                    broken = False
            elif bit_map & (1 << (ord(w) - ord('a'))):

                broken = True

        return cnt