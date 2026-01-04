/**
 * @param {number[][]} intervals
 * @return {number}
 */
var eraseOverlapIntervals = function(intervals) {
    // Sort interval by start and end is undraw criteria
    // Check if is overlap count and merge
    intervals.sort(compare)
    let prev = intervals[0];
    let count = 0;

    for(let i = 1; i < intervals.length; i++){
        let curr = intervals[i];
        if(isNotOverlapping(prev,curr)){
            prev = curr;
        }else{
             if(contains(prev,curr)){
                prev = curr;
             }

            count++;
        }
    }

    return count;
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
    return a[start] <= b[start] && a[end] <= b[start]
}

function merge_overlapping_intervals(a, b){
    if(!a) return b;
    if(!b) return a;
    const start = 0;
    const end = 1;
  return [Math.min(a[start], b[start]), Math.max(a[end], b[end])]
}

const intervals = [[-52,31],[-73,-26],[82,97],[-65,-11],[-62,-49],[95,99],[58,95],[-31,49],[66,98],[-63,2],[30,47],[-40,-26]]
const res = eraseOverlapIntervals(intervals)
console.log(res)