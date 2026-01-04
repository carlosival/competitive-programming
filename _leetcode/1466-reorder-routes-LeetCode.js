/**
 * @param {number} n
 * @param {number[][]} connections
 * @return {number}
 */
var minReorder = function(n, connections) {
    let count = {count: 0};

    const ugraph = undirectGraph(connections,n);
    dfs(0,-1,ugraph,count)

    return count.count
};



function dfs(curr,parent,ugraph,count){
    for(const { next, sign}  of ugraph[curr]){
        if(parent !== next){
            if(sign){
               count.count++;  
            }
            dfs(next,curr,ugraph,count)
        }
    }
}

function undirectGraph(connections,n){
    const undirectGraph = new Array(n);
    for(let idx = 0; idx < n; idx++){
        undirectGraph[idx] = new Array();
    }
    const src = 0;
    const dst = 1;
    const real = true;
    const fake = false;

    for(const con of connections){
        undirectGraph[con[src]].push({next:con[dst],sign:real});
        undirectGraph[con[dst]].push({next:con[src],sign:fake});
    }

    return undirectGraph
}

const n = 6
const connections = [[0,1],[1,3],[2,3],[4,0],[4,5]]

const res = minReorder(n,connections)
console.log(res)