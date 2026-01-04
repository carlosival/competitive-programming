/**
 * @param {number} numCourses
 * @param {number[][]} prerequisites
 * @return {number[]}
 */
var findOrder = function(numCourses, prerequisites) {
    const graph = getGraph(numCourses,prerequisites) 
    return topoSortKhan(graph)
};

function topoSortKhan(graph){
    const topOrder = [];
    const inDegree = getInDegree(graph);
    const processQueue = [];
    // Add to processQueue elements with zero
    inDegree.forEach((val,idx) => {if(val === 0) processQueue.push(idx)})
    while(processQueue.length !== 0){
        let curr = processQueue.shift();
         topOrder.push(curr)
        // Go Through their adj list and decrement by 1 inDegree
        for(const edge of graph[curr]){
            --inDegree[edge];
            if(inDegree[edge] === 0) processQueue.push(edge)
        }

    }
    // Check for cycles
    return topOrder.length === graph.length? topOrder : []
}


function getInDegree(graph){

    const inDegree = new Array(graph.length).fill(0);

    for(const vertx of graph){
       for(const edges of vertx){
          inDegree[edges]++;
       }
    }

    return inDegree;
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


const numCourses = 2; 
const prerequisites = [[1,0]]

const res = findOrder(numCourses,prerequisites)
console.log(res)