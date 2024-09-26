function isAlternative(prevValue, currA, currB){
    if(prevValue ===  null) return currB - currA === 1
    if(prevValue === 1) return currB - currA === -1  
    if(prevValue === -1) return currB - currA === 1

    return false;
}

/**
 * @param {number[]} nums
 * @return {number}
 */
var alternatingSubarray = function(nums) {
    let maxAlternating = 0;
    let prevValue = null
    let count = 0
    let index = 0; 
    let j = 0;
    for(let i = 0; i < nums.length-1; i++){
       count = 1
       index = i  
       j = i+1;
       prevValue = null
      while( j < nums.length && isAlternative(prevValue,nums[index], nums[j])){
          count++;
          prevValue = nums[j] - nums[index]
          index++;
          j++
      }
        if( count > 1)  maxAlternating = Math.max(maxAlternating, count)
      } 
    return maxAlternating;
};

const nums = [2,3,4,3,4]
const res = alternatingSubarray(nums)

console.log(res)