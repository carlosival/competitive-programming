from typing import List 

class UnionFind:

    def __init__(self, n):

        self.parent = [0] * n
        self.size = [1] * n

        for i in range(n):

            self.parent[i] = i


    def find(self, v):

        if v == self.parent[v]:
            return v

        self.parent[v] = self.find(self.parent[v])  

        return self.parent[v]  

    def union(self, a, b):

        pa = self.find(a)
        pb = self.find(b)

        if pa != pb:

            if self.size[pb] < self.size[pa]:

                pb, pa = pa, pb

            self.parent[pa] = pb

            self.size[pb] += self.size[pa]             


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:


        union_find = UnionFind(n)
        res = n
    
        for edge in edges:
            if union_find.find(edge[0]) != union_find.find(edge[1]):
                union_find.union(edge[0],edge[1])
                res-=1

        return res

        
    

n=6
edges=[[0,1],[2,3],[4,5],[1,2],[3,4]]

sol = Solution()

res = sol.countComponents(n,edges)