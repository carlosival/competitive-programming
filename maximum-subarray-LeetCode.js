
/**
 * Kadane's Algo
 * 
 */

/**
 * @param {number[]} nums
 * @return {number}
 */
 function maxSubArray (nums) {
   
   let maxSumSubArray = nums[0];
   let localSubArray = nums[0];

   for(let i = 1; i <nums.length; i++){
    
    localSubArray = Math.max(localSubArray + nums[i], nums[i]);

    if(localSubArray > maxSumSubArray){
        maxSumSubArray = localSubArray;
    }
   }
 
   return maxSumSubArray;

};

 /** Este es el subarray que parte de los dos elementos centrales por eso se suma */
 function crossMaxSubArray(arr, lowIndex, mediumIndex, highIndex){
 let sum = 0;
 let left_sum = arr[mediumIndex];
 for(let i = mediumIndex; i >= lowIndex; i--){
    sum += arr[i];
    left_sum = Math.max(left_sum, sum);
 }
 sum = 0;
 let right_sum = arr[mediumIndex]; 
 for(let i = mediumIndex; i <= highIndex; i++){
  sum += arr[i]
  right_sum = Math.max(right_sum, sum);
 }

 return Math.max(Math.max(left_sum,right_sum), left_sum + right_sum - arr[mediumIndex]);
}

/** Divide and Conquer approach */
/**
 * @param {number[]} nums
 * @return {number}
 */
 function maxSubArrayDivConquer(nums) {
   // Find The middle and divide
   if(nums.length === 1 ){
    return nums[0];
   }
   let middle = Math.floor(nums.length/2) 
   let arrleft = nums.slice(0,middle)
   let arrright = nums.slice(middle,nums.length)

  let maxLeft = maxSubArrayDivConquer(arrleft)
  let maxRight = maxSubArrayDivConquer(arrright)
 
  let maxCross = crossMaxSubArray(nums,0,Math.floor(nums.length/2),nums.length - 1)

  return Math.max(Math.max(maxLeft,maxRight),maxCross)

 };
 
/* let array1 = [7, -6, 5, 4, -2, 1];
let array = [-2, 1];
let low = 0;
let medium = Math.floor(array.length/2)
let high = array.length -1
let css = crossMaxSubArray(array,low,medium,high)
console.log(css) */

// const result = maxSubArray([-2,1,-3,4,-1,2,1,-5,4])
const resultdiv = maxSubArrayDivConquer([-2,1,-3,4,-1,2,1,-5,4])
//  console.log(result)
console.log(resultdiv)