/**
 * @param {number[]} nums
 * @return {number}
 */
var rob = function(nums) {
    const maxRob = []
    maxRob[0] = nums[0]
    let max = nums[0]
    let second = null
    let third = null

    for(let i = 1; i < nums.length; i++){
      second = maxRob[i-2] !== undefined? maxRob[i-2] : 0
      third = maxRob[i-3] !== undefined? maxRob[i-3] : 0
      maxRob[i] = nums[i] + Math.max(second, third)
      max = Math.max(max,maxRob[i])
    }

    return max
};

const nums = [1,2,3,1]

const res = rob(nums)