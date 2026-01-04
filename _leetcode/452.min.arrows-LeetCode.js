/**
 * @param {number[][]} points
 * @return {number}
 */
var findMinArrowShots = function(points) {
    points.sort(compare)
    let prev = points[0];
    let count = 0;
    for(let i = 1; i < points.length; i++){
        let curr = points[i];
        if(isNotOverlapping(prev,curr)){
            prev = curr;
            count++
        }else{
             if(contains(prev,curr)){
                prev = curr;
             }

        }
    }

    return count+1;
};

function compare(a,b){
   
    if(a[0] == b[0]) return a[1] - b[1] 
    return a[0] - b[0]
    
}

function contains(a,b){
    const start = 0;
    const end = 1;
    return a[start] <= b[start] && a[end] >= b[end]
}

function isNotOverlapping(a,b){
    if(!a || !b ) return true
    const start = 0;
    const end = 1;
    return a[start] < b[start] && a[end] < b[start]
}

const points = [[10,16],[2,8],[1,6],[7,12]];
const res = findMinArrowShots(points)
console.log(res)