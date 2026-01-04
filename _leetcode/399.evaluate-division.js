/**
 * @param {string[][]} equations
 * @param {number[]} values
 * @param {string[][]} queries
 * @return {number[]}
 */
var calcEquation = function(equations, values, queries) {

    const res = [];
    const graph = getGraph(equations,values)
    
    for(const query of queries){
        const already = new Set();
        // Check both values are part of the equation
        let val = graph.has(query[0]) && graph.has(query[1])? dfs(query[0],graph,already,query[1],1) : -1  
        res.push(val)
    }

    return res;
};

function getGraph(connections, weight){
 const graph = new Map();
 let idx = 0 
 for(let connnection of connections){
    let src = connnection[0]
    let dst = connnection[1]
    
    if(!graph.has(src)){
        graph.set(src,[{dst:dst, weight: weight[idx] }])
    }else{
        graph.get(src).push({dst:dst, weight: weight[idx] })
    }

    if(!graph.has(dst)){
        graph.set(dst,[{dst:src, weight: 1/weight[idx] }])
    }else{
        graph.get(dst).push({dst:src, weight: 1/weight[idx] })
    }
    idx++;
 }
 return graph;
}

function dfs(curr,graph,already,stop,acc){

    if(curr === stop) return acc
    already.add(curr)
    for(const {dst, weight} of graph.get(curr)){
      if(!already.has(dst)){ 
      let res = dfs(dst,graph,already,stop,acc*weight)
      if(res !== -1) return res 
    }
    }
   return -1
}

//Example2
const equations2 =
[["x1","x2"],["x2","x3"],["x3","x4"],["x4","x5"]]
const values2 =
[3.0,4.0,5.0,6.0]
const queries2 =
[["x1","x5"],["x5","x2"],["x2","x4"],["x2","x2"],["x2","x9"],["x9","x9"]]

//Example 3
const equations3 = [["a","b"]];
const values3 = [0.5];
const queries3 = [["a","b"],["b","a"],["a","c"],["x","y"]];

const res = calcEquation(equations2,values2,queries2)