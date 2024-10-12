from typing import List

class Solution:
    def camelMatch(self, queries: List[str], pattern: str) -> List[bool]:

        res = []

        for query in queries:
            ptrq = 0
            ptrp = 0
            ok = True
            while ptrq < len(query) and ok:

                if ptrp < len(pattern) and query[ptrq] == pattern[ptrp]:
                    ptrq+=1
                    ptrp+=1
                else:
                    if query[ptrq].islower():
                        ptrq+=1
                    else:
                        ok = False

            res.append(ptrp == len(pattern) and ok)

        return res    
    
queries = ["FooBar","FooBarTest","FootBall","FrameBuffer","ForceFeedBack"]
pattern = "FB"

sol = Solution()
res = sol.camelMatch(queries, pattern)

print(res)