/**
 * @param {number[]} piles
 * @param {number} h
 * @return {number}
 */
var minEatingSpeed = function(piles, h) {
    const ans = {ans: -1}
    const max = Math.max(...piles);
    const min = 1;

    bs(min,max,piles,h,ans)

    return ans.ans
};

function howManyHours(val,piles){

    let sum = 0;

    for(let pile of piles){
        if(pile < val){
            sum+=1
        }else{
            let resto = pile%val
            let div = Math.floor(pile/val)
            sum += div
            if(resto !== 0) sum+=1
        }
    }
    return sum
}

function bs(start,end,piles,maxhours,ans){
   if( start > end){
     return;
   }
   let mid = Math.floor((start+end)/2)

   let totalHours = howManyHours(mid,piles)

   if(totalHours === maxhours){
      ans.ans = mid
      end = mid-1 
   }
   else if(totalHours > maxhours){
     start = mid+1
   }else if(totalHours < maxhours){
     ans.ans = mid
     end = mid-1    
   }
   return bs(start,end,piles,maxhours,ans)
}

const piles = [312884470] 
const h = 312884469

const result = minEatingSpeed(piles,h)