

class TopologicalSort:

   def topo_sort(g):
      ...

   def topo_sort_khan(g):
      ...


// Asuming that the graph is ADG and represented as adjList [[1,2],[2,3],[],[]] where index himself is the vert
function topoSort(graph){
 const topOrder = [] 
 const visited = new Set()
 const resultStack = []
 for(let vertx in graph){
    let vtx = Number(vertx)
    if(!visited.has(vtx)){
        dfs(vtx,visited, resultStack,graph)
    }

 }  
 
 return resultStack
}


function dfs(currNode,visited,resultStack,graph){
   
   // Do something with the node
   console.log(currNode)
   visited.add(currNode)
   
   let edges = graph[currNode] // Adjcencit List
   
   for(let edge of edges){ 
      if(!visited.has(edge)) {
       dfs(edge,visited,resultStack,graph)
      }
   }
   
   resultStack.push(currNode)

}




const graph = [[1,2],[2,3],[],[]]
const graphcycle = [[1],[2,3],[0],[]]

const res = topoSortCycle(graph)