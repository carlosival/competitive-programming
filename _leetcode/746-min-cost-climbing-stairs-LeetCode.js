/**
 * @param {number[]} cost
 * @return {number}
 */
var minCostClimbingStairs = function(cost) {
    const memoMin = [] 
     memoMin[0] = cost[0]
     memoMin[1] = cost[1]
    if(cost.lenghth === 2 ) return Math.min( memoMin[0],memoMin[1])
    for(let i =  2; i <= cost.length; i++){
      let costo = cost[i] === undefined? 0: cost[i]  
      memoMin.push(costo + Math.min( memoMin[i-1],memoMin[i-2]))
    }
   
    return memoMin[cost.length]
};