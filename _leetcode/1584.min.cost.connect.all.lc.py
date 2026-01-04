from queue import PriorityQueue
from typing import List

# Rank by size
class UnionFind: 

    def __init__(self, n):

        self.parent = list(range(n))
        self.size = [1] * n

    
    def find(self,a):

        if a == self.parent[a]:
            return a
        
        self.parent[a] = self.find(self.parent[a]) # Path compression

        return self.parent[a]

    
    def union(self,a,b) -> bool:
        
        p_a = self.find(a)
        p_b = self.find(b)

        if p_a != p_b:
            if self.size[p_a] < self.size[p_b]:

                p_a, p_b = p_b, p_a

            self.parent[p_b] = p_a
            self.size[p_a] += self.size[p_b]  

            return True  

        return False
    
    def connected(self, a, b):        
        return self.find(a) == self.find(b)

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:

        n = len(points)
        djset = UnionFind(n)    
        edges = PriorityQueue()
        len_mst = 0
        total_weight = 0
        
        for u in range(n):
            for v in range(u+1,n):
                weight = abs( points[u][0] - points[v][0]) + abs( points[u][1] - points[v][1])
                edges.put((weight, (u, v)))
        
        while edges and len_mst < n -1:

            weight, edge = edges.get()
            u,v = edge

            if djset.union(u, v):
                len_mst+=1
                total_weight += weight

        return total_weight