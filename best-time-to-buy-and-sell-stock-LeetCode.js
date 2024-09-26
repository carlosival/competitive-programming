/**
* @param {number[]} prices
* @return {number}
*/
var maxProfitRrecursive = function(prices) {
   const max = {max:0}
   maxProfitHelper(0,prices,max,prices[0],prices[0])
   return max.max
};

function maxProfitHelper(idx,prices,max,low,high){

if(idx >= prices.length){
  return;
}else if(low === null || prices[idx] < low){
   return  maxProfitHelper(idx+1,prices,max,prices[idx],null)
}else if(high === null || prices[idx] > high){
   max.max = Math.max(max.max, prices[idx] - low)
  return maxProfitHelper(idx+1,prices,max,low,prices[idx])
}else{
    maxProfitHelper(idx+1,prices,max,low,high)
}

}


const prices = [7,1,5,3,6,4]
const res = maxProfitRrecursive(prices)

console.log(res)