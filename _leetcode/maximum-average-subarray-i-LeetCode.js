/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
var findMaxAverage = function(nums, k) {
    let arr = nums
    let lower = 0;
    let upper = k;
    let calc = 0;
    let max = 0
    // fill the windows
    while(lower < upper && lower < arr.length){
      calc += arr[lower]/k
      lower++;
    }
  
  max = calc   
  // slid the windows
  for(let i = lower; i < arr.length;i++){
    // remove firts
    let firts = i - k
    calc-=arr[firts]/k
    // add new
    calc+= arr[i]/k

    max = Math.max(calc,max)
  }

  return max
};

const nums = [1,12,-5,-6,50,3] 
const k = 4

const res = findMaxAverage(nums,k)

console.log(res)