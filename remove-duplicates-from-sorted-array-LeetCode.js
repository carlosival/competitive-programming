/* https://leetcode.com/problems/where-will-the-ball-fall/ */


/**
 * @param {number[]} nums
 * @return {number}
 */
 var removeDuplicates = function(nums) {
    let i = 0;
    let j = 0;
    let count = 0;
    while(i < nums.length){
     j = i+1;
     count = 0;
     while(nums[i] === nums[j] && j < nums.length){
        j++;
        count++;
     }
     if(count > 0){ // There are repetitions to remove slice array from i to j
            nums.splice(i+1,count)
     }
     i++;
    }
    return nums.length;
};

function removeDuplicatesOPtimo(nums){
        let k = 1;
        for(let i= 1; i < nums.length; i++){
            if(nums[i] !== nums[i-1]){
            nums[k] = nums[i]    
            k++;
            }
        }

        return k;
}

const nums = [0,0,1,1,1,2,2,3,3,4]

const clean=removeDuplicatesOPtimo(nums);

console.log(clean);
console.log(nums)