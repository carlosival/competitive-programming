/**
 * @param {number[]} nums
 * @return {number[][]}
 */
var threeSum = function(nums) {

    nums.sort((a,b)=>a-b);   
    let res = [];
    let right = nums.length-1;
    let left = 0;
    for(let i= 0; i< nums.length;i++){
        if(nums[i] <= 0 && nums[i] !== nums[i-1]){
        
        left = i+1;
        right = nums.length-1;
        while(left < right){
            let current_sum = nums[i] + nums[left] + nums[right];
            if( current_sum < 0)left++;
            if( current_sum > 0) right--;
            if(current_sum === 0) {
                res.push([nums[i],nums[left],nums[right]])
                while(nums[left] === nums[left+1] && left <  right){
                    left++
                }
                while(nums[right] === nums[right-1] && left <  right){
                    right--
                }
                left++;
                right--;
            }
        }

     }
    }
    return res;
};

const nums = [-1,0,1,2,-1,-4];
const res = threeSum(nums);
console.log(res)