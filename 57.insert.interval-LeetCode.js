/**
 * @param {number[][]} intervals
 * @param {number[]} newInterval
 * @return {number[][]}
 */
var insert = function(intervals, newInterval) {
    if(intervals.length == 0) return [newInterval];
    const res = []
    let newInserted = false;
    for(let i = 0; i < intervals.length; i++){
        const interv = intervals[i];
        if(newInserted){
            if(isNotOverlapping(res[res.length-1],interv)){
                res.push(interv);
            }else{
                res.push(merge_overlapping_intervals(res.pop(),interv))   
            }
        }else{
            if(compare(interv,newInterval) < 0){
                res.push(interv);
            }else{
                newInserted = true;
                --i;
                if(isNotOverlapping(res[res.length-1],newInterval)){
                   res.push(newInterval);
                }else{
                    res.push(merge_overlapping_intervals(res.pop(),newInterval))
                    
                }
            }

        }
    }
    //Si no he insertado el todavia ponerlo al final dependiendo si overlapping or not
    if(!newInserted){
        if(isNotOverlapping(res[res.length-1],newInterval)){
            res.push(newInterval);
        }else{
            res.push(merge_overlapping_intervals(res.pop(),newInterval))
        }
    }

  return res;
};

function compare(a,b){
   
    if(a[0] == b[0]) return a[1] - b[1] 
    return a[0] - b[0]
    
}

function isNotOverlapping(a,b){
    if(!a || !b ) return true
    const start = 0;
    const end = 1;
    return a[start] < b[start] && a[end] < b[start]
}

function merge_overlapping_intervals(a, b){
    if(!a) return b;
    if(!b) return a;
    const start = 0;
    const end = 1;
  return [Math.min(a[start], b[start]), Math.max(a[end], b[end])]
}

const intervals = [[1,5]];
const newInterval = [2,7]; 

const res = insert(intervals,newInterval);

for( const i of res){
console.log(i)
}
