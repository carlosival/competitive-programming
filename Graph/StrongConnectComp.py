from collections import defaultdict
import math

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


class SCC:

    def reverse_graph(self, graph: Graph, n):

        rev_graph = Graph(n)

        for src in range(n):
            for dst in graph.graph[src]:
                rev_graph.graph[dst].append(src)


        return rev_graph



    def KosajaruSCC(self, graph: Graph, n ):

        #DFS to get Order

        stack = []
        order = []
        
        visit = set()

        for vrt in range(n):
            
            if vrt not in  visit:   
                tmp = []
                stack.append(vrt)
                
            
                while stack:

                    vrt = stack.pop()
                    tmp.append(vrt)
                    visit.add(vrt)
                    
                    for dst in graph.graph[vrt]:
                        if dst not in visit:
                            stack.append(dst)

                         
                order.extend(tmp[::-1])   # This can be improve and update on the Fly? 
                        


        rever_graph = self.reverse_graph(graph, n)
        
        
        visit.clear()
        stack = []
        scc = []
        while order:
            
            vrt = order.pop()
            
            if vrt not in visit:
                
                comp = []
                stack.append(vrt)

                while stack:

                    vrt = stack.pop()
                    visit.add(vrt)
                    comp.append(vrt)
                    for dst in rever_graph.graph[vrt]:
                        if dst not in visit:
                            stack.append(dst)
                        

                scc.append(comp)

        return scc

    def TarjanSCC(self, graph: Graph, n):   
            
            discovery_times = [-1] * n
            low_link = [-1] * n
            visit = [False] * n
            stack = []
            in_stack = [False] * n
            disc_time = [0]
            sccs = []
            
            def dfs(curr_v):

                discovery_times[curr_v] = low_link[curr_v] = disc_time[0]
                disc_time[0]+=1

                stack.append(curr_v)
                in_stack[curr_v] = True
                visit[curr_v] = True

                for nei_v in graph.graph[curr_v]:

                    if not visit[nei_v]:

                        dfs(nei_v)

                        low_link[curr_v] = min(low_link[curr_v], low_link[nei_v])

                    else:
                        if in_stack[nei_v]:
                            low_link[curr_v] = min(low_link[curr_v], low_link[nei_v])

                
                if  discovery_times[curr_v] == low_link[curr_v]: #Check beggining of a SCC or cycle
                    scc = []    
                    
                    while stack:

                        elem = stack.pop()
                        in_stack[elem] = False
                        scc.append(elem)

                        if elem == curr_v: #Check beggining of a SCC or cycle

                            break


                    sccs.append(scc)

            
            
            for vrtx in range(n):

                if not visit[vrtx]:
                    dfs(vrtx)

            return sccs


def test_kosaraju(edges):
    
    g = Graph(6)
    
    for u, v in edges:
        g.add_edge(u, v)
    
    sccs = SCC()

    strong_c_result = sccs.KosajaruSCC(g, 6)

    # Convert to sorted lists for comparison
    assert sorted(map(sorted, strong_c_result)) == sorted(map(sorted, [[0, 1, 2], [3], [4], [5]])), "Test Failed ❌"
    print("Test Passed ✅")
    
    return strong_c_result


def test_tarjan(edges):
    
    g = Graph(6)
    
    for u, v in edges:
        g.add_edge(u, v)
    
    sccs = SCC()

    strong_c_result = sccs.TarjanSCC(g, 6)

    # Convert to sorted lists for comparison
    assert sorted(map(sorted, strong_c_result)) == sorted(map(sorted, [[0, 1, 2], [3], [4], [5]])), "Test Failed ❌"
    print("Test Passed ✅")
    
    return strong_c_result


#res_kosaraju = test_kosaraju([(0, 2), (2, 1), (1, 0), (2, 3), (3, 5), (4, 0)])

res_tarjan = test_tarjan([(0, 2), (2, 1), (1, 0), (2, 3), (3, 5), (4, 0)])

print(res_tarjan)