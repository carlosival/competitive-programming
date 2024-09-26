/**
 * @param {number[]} nums
 * @return {void} Do not return anything, modify nums in-place instead.
 */
 var moveZeroes = function(nums) {
    
    let z = -1;
    let tmp = 0;
    for(let i=0; i < nums.length; i++){
       if(nums[i]!==0 && z !== -1){
         
        // swap
         tmp = nums[i]
         nums[i] = nums[z]
         nums[z] = tmp

         // update z with the new index
         z = nums[z+1] === 0 ? z+1: i;
       }
       if(nums[i] === 0 && z===-1){
        z = i
       }
    
    }


};

nums = [0];
moveZeroes(nums);
console.log(nums);