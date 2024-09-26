/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
var maxOperations = function(nums, k) {
    nums.sort((a, b) => a - b)

    let i = 0;
    let j = nums.length-1;
    let op = 0;
    let sum = 0;
    while(i < j){
        sum = nums[i] + nums[j]

        if(sum === k){
            op++;
            i++;
            j--;
        }else if( sum > k){
           j--;
        }else{
           i++;
        }

    }

    return op
};

const nums = [4,4,1,3,1,3,2,2,5,5,1,5,2,1,2,3,5,4]
const k = 2

const res = maxOperations(nums, k)

console.log(k)