/**
 * @param {number[]} prices
 * @return {number}
 */
var maxProfit = function(prices) {
    const max = {max:0}
    maxProfitHelper(0,prices,max,null,null)
    return max.max
};


function maxProfitHelper(idx,prices,max,high,low){
    if(idx >= prices.length){
        return;
    }
        if(isStartIncreasing(low,high,idx,prices) || isEndIncreasing(low,high,idx,prices)){
           
            let tmp
            if(idx === prices.length-1 && prices[idx] > high){
                tmp = prices[idx]
            }else{
                tmp = high 
            }
        if(low !== null && high !== null){
            max.max += tmp - low
           }   
           low = prices[idx]
           high = null
        }else {
           high = prices[idx] 
        }

        maxProfitHelper(++idx,prices,max,high,low)
}

function isEndIncreasing(_,high,idx,arr){
    return idx === arr.length-1  || arr[idx] < high
}

function isStartIncreasing(low,_,idx,arr){
    return low === null || arr[idx] < low
}

const prices = [1,2]
const res = maxProfit(prices)
console.log(res)
