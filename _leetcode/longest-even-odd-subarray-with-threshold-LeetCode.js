/**
 * @param {number[]} nums
 * @param {number} threshold
 * @return {number}
 */

 var longestAlternatingSubarray = function(nums, threshold) {
     
 let max = 0;
 let acc = 0;
 let j = 0;
 for(let i = 0; i < nums.length; i++){
     if(nums[i] % 2 === 0 && nums[i] <= threshold){
     let j= i
     acc = 1
     while(j < nums.length-1 && nums[j] % 2 !== nums[j + 1] % 2 && nums[j] <= threshold && nums[j+1] <= threshold){
      acc+=1;
      j++;
     }
     if(acc > max) max = acc
     } 
 
 }
  return max;
 } 
 

 const arr = [2,3,4,5]
 const res = longestAlternatingSubarray(arr,4)
 console.log(res)