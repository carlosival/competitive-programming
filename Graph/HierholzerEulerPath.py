class Solution:

    """
        g would be a array from nodes to 0-n g[i] = adj list representation
    """

    def dfs(self, start, out_degree):
        
        stack = [start]

        while stack:

            node = stack.pop()

            if out_degree[node]:
                out_degree[node]-=1


    def countInoutDegree(self, graph, n):

        in_degree = [0] * n
        out_degree = [0] * n

        for node in range(n):
            out_degree[node] = len(graph[node])
            for  adj in graph[node]:
                in_degree[adj]+=1
        return in_degree, out_degree

    def hasEulerianPath(self, in_degree, out_degree):
        ...

    def findStartNode(self):  
        ...   

    def Hierholzer(self, graph, n):
        edges = sum(len(x) for x in graph)
        path = []
        
        in_d, out_d = self.countInoutDegree(graph, n)
        
        if self.hasEulerianPath(in_d, out_d):

            self.dfs(self.findStartNode())

            return path if len(path) == edges + 1 else None


        return None


        



    