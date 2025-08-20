from queue import PriorityQueue


""" Each graph is represented as:

Nodes labeled from 0 to N-1
Edges given as undirected pairs (u, v), meaning there is a edge from u to v and viceversa """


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



class Graph:

    def __init__(self, n, edges):
        self. n = n
        self.graph = [[] for _ in range(n)] # Adjacency List graph representation
    

        for edge in edges:
            self.graph[edge[0]].append(edge[0])
            self.graph[edge[1]].append(edge[0])
    
    # There is verteces from source to destination
    
    def add_edge( self, src, dst):

        self.graph[src].append(dst)
        self.graph[dst].append(src)



class MST:

    def __init__(self, n, edges):
        self.n = n
        self.edges = edges
        self.graph = Graph(n, edges)

    
    def Prim(self):
        ...

    def lazyPrim(self):
        
        visit = [False] * self.n

        min_edge = min(self.edges, key = lambda x : x[0])

        pq = PriorityQueue()

        pq.put((min_edge[0],min_edge[1]))

        min_cost = 0

        while pq:

            _, (cost, src) =  pq.get()

            if not visit[src]:

                visit[src] = True

                min_cost+= cost

                for edge in self.graph.graph[src]:

                    if not visit[edge[1]]:
                        pq.put( (edge[0], edge[1]) )

    """
        n: number of vertices (0-indexed)
        edges: list of (weight, u, v) tuples
        Returns: (total_weight, mst_edges)
    """

    def Kruskal(self, n, edges):

        mst_edges = []
        total_weight = 0

        djset = UnionFind(n)

        edges.sort()

        i = 0

        while len(mst_edges) < n-1 and i < len(edges):
                weight, u, v = edges[i]
                
                if djset.union(u, v):

                    mst_edges.append( (weight, u, v))
                    total_weight+= weight
                i+=1

    

        return (total_weight, mst_edges)


