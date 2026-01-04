/**
 * @param {number[]} spells
 * @param {number[]} potions
 * @param {number} success
 * @return {number[]}
 */
var successfulPairs = function(spells, potions, success) {
    const arr = []
    potions.sort((a,b) => a-b)

    for(let i= 0; i < spells.length; i++){
      let pos =  binarySearchWhereShouldBe(success,spells[i],0,potions.length-1,potions)
      arr.push(potions.length - pos)
    }
    return arr
};

function binarySearchWhereShouldBe(target, mul, start, end, sortedArr){
  let mid = null
  let arrval = null
  let pos = -1
while(start <= end){
    mid = Math.floor((start+end)/2)
    arrval = sortedArr[mid]*mul
    if(target === arrval){
      pos = mid
      end = mid-1
    }else if(target < arrval){
       end = mid-1
    }else if(target > arrval){
        start = mid+1
    }
  }
   return pos === -1? start : pos
}

const spells =
[40,11,24,28,40,22,26,38,28,10,31,16,10,37,13,21,9,22,21,18,34,2,40,40,6,16,9,14,14,15,37,15,32,4,27,20,24,12,26,39,32,39,20,19,22,33,2,22,9,18,12,5]
const potions =
[31,40,29,19,27,16,25,8,33,25,36,21,7,27,40,24,18,26,32,25,22,21,38,22,37,34,15,36,21,22,37,14,31,20,36,27,28,32,21,26,33,37,27,39,19,36,20,23,25,39,40]
const success =
600


binarySearchWhereShouldBe(25,1,0,potions.length-1,potions.sort((a,b)=> a-b))

//const res = successfulPairs(spells, potions, success)