/**
 * @param {number[][]} intervals
 * @return {number[][]}
 */
var merge = function(intervals) {
    intervals.sort((a,b)=>{
        if(a[0] == b[0]) return a[1] - b[1] 
        return a[0] - b[0]
    })
    const res = []  
    const prev = null

    for(let i=0; i < intervals.length;i++){
       if(!isNotOverlapping(res[res.length -1],intervals[i])){
           res.push(merge_overlapping_intervals(res.pop(),intervals[i]))
       }else{
         res.push(intervals[i])
       }
    }

    return res;
};

function isNotOverlapping(a,b){
    if(!a || !b ) return true
    const start = 0;
    const end = 1;
    return a[start] < b[start] && a[end] < b[start]
}

function merge_overlapping_intervals(a, b){
    const start = 0;
    const end = 1;
  return [Math.min(a[start], b[start]), Math.max(a[end], b[end])]
}

const intervals = [[1,4],[4,5]];



