from typing import List

""" Each graph is represented as:

Nodes labeled from 0 to N-1
Edges given as directed pairs (u, v), meaning there is a directed edge from u to v """

class Graph:

    def __init__(self, n):
        self. n = n
        self.graph = [[] for _ in range(n)] # Adjacency List graph representation

    # There is verteces from source to destination
    
    def add_edge( self, src, dst):

        self.graph[src].append(dst)
        self.graph[dst].append(src)


class Solution:

    

    def dfs( self, curr_v: int, dir_ansc_v: int, graph: Graph, disc: List[int], low_link: List[int], time: List[int], visit: List[bool] ,res: List[List [int]] ):   
            
                 
                disc[curr_v] = low_link[curr_v] = time[0]
                time[0]+=1
                visit[curr_v] = True

                for nei_v in graph.graph[curr_v]:
                    if nei_v != dir_ansc_v:
                        if not visit[nei_v]:

                            self.dfs(nei_v, curr_v, graph, disc,low_link, time, visit, res)
                            
                            low_link[curr_v] = min(low_link[curr_v], low_link[nei_v])

                            if  low_link[nei_v] > disc[curr_v] :

                                res.append([curr_v, nei_v])

                        else:

                            low_link[curr_v] = min(low_link[curr_v], low_link[nei_v])
                            



    def criticalConnections(self, n: int, connections: List[List[int]]) -> List[List[int]]:


            discovery_times = [-1] * n
            low_link = [-1] * n
            visit = [False] * n
            disc_time = [0]
            bridges = []

            graph = Graph(n)

            for con in connections:

                graph.add_edge( con[0], con[1])

            self.dfs(0, 0, graph, discovery_times, low_link, disc_time, visit, bridges)

            return bridges


n = 4
connections = [[0,1],[1,2],[2,0],[1,3]]

sol = Solution()

res = sol.criticalConnections(n, connections)

print(res)