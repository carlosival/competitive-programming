/**
 * @param {number} numCourses
 * @param {number[][]} prerequisites
 * @return {boolean}
 */
var canFinish = function(numCourses, prerequisites) {
  const graph = getGraph(numCourses,prerequisites) 
  return topoSortCycle(graph)
  
};

function dfsCycle(currNode,visited,path,resultStack,graph){
   
  // Do something with the node
  console.log(currNode)
  path.add(currNode)
  
  let edges = graph[currNode] // Adjcencit List
  
  for(let edge of edges){ 
     if(path.has(edge)){ 
      return true;
     } 
     if(!visited.has(edge)) {
      if(dfsCycle(edge,visited,path,resultStack,graph)) return true
     }
  }
  
  resultStack.push(currNode)
  visited.add(currNode)
  path.delete(currNode)
  return false;
}

function topoSortCycle(graph){

const visited = new Set()
const path = new Set()
const resultStack = []
for(let vertx in graph){
let vtx = Number(vertx)
if(!visited.has(vtx)){
  if(dfsCycle(vtx,visited, path,resultStack,graph)) return false
}

}  

return resultStack.length === graph.length
}



function getGraph(numCourses,prerequisites){
const src = 0
const dst = 1  
const graph = Array.from(new Array(numCourses), ele => new Array())

for(let pre of prerequisites){
      graph[pre[src]].push(pre[dst])  
}

return graph
}

const numCourses = 3; 
const prerequisites = [[0,1],[2,0],[1,2]]
const res = canFinish(numCourses,prerequisites)