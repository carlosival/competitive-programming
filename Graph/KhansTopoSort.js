// Asuming that the graph is DG and represented as adjList [[1,2],[2,3],[],[]] where index himself is the vert
function topoSortKhan(graph){
    const topOrder = [];
    const inDegree = getInDegree(graph);
    const processQueue = [];
    // Add to processQueue elements with zero
    inDegree.forEach((val,idx) => {if(val === 0) processQueue.push(idx)})
    let idxOrder = 0;
    while(processQueue.length !== 0){
        let curr = processQueue.shift();
         topOrder[idxOrder++] = curr
        // Go Through their adj list and decrement by 1 inDegree
        for(const edge of graph[curr]){
            --inDegree[edge];
            if(inDegree[edge] === 0) processQueue.push(edge)
        }

    }
    // Check for cycles
    return topOrder.length === graph.length ? topOrder : null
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

const graph = [[],[0]]
const res = topoSortKhan(graph)