/**
 * @param {number[]} nums
 * @return {number}
 */
var findPeakElement = function(nums) {
    return bs(0,nums.length-1,nums)
};

function bs(start,end,nums){
  if(start > end){
    return -1
  }
  let mid = Math.floor((start+end)/2)

  if(isPeak(mid,nums)){
    return mid
  }

 let left = bs(start,mid-1,nums)
 if(left !== -1) return left

 return bs(mid+1,end,nums)

}

function isPeak(index, nums){
    let prev = nums[index-1] === undefined? Number.NEGATIVE_INFINITY : nums[index-1]
    let next = nums[index+1] === undefined? Number.NEGATIVE_INFINITY : nums[index+1]
    return nums[index] > prev && nums[index] > next
}

const nums = [1,2,3,1]

const res = findPeakElement(nums)