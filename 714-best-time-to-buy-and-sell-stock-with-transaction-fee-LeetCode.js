/**
 * @param {number[]} prices
 * @return {number}
 */
var maxProfit = function(prices,fee) {
    const max = {max:0}
    maxProfitHelper(0,prices,max,null,null,fee)
    return max.max
};


function maxProfitHelper(idx,prices,max,high,low,fee){
    if(idx >= prices.length){
        return;
    }
        if(low === null || prices[idx] < low){
           if(low !== null && high !== null){
            let profit =   (high - low)-fee
            if(profit > 0){
            max.max += profit
            }
           }   
           low = prices[idx]
           high = null
        }else if(high === null || prices[idx] > high){
           high = prices[idx] 
           if(idx === prices.length -1){
            let profit =   (high - low)-fee
            if(profit > 0){
            max.max += profit
            }
           }
        }else {
            let profit =   (high - low)-fee
            if(profit > 0){
            max.max += profit
            low = prices[idx]
            high = null
            }
            
        }

        maxProfitHelper(++idx,prices,max,high,low,fee)
}


const prices = [1,3,7,5,10,3]
const fee = 3

const res = maxProfit(prices,fee)
console.log(res)