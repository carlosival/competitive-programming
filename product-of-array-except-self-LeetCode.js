/**
 * @param {number[]} nums
 * @return {number[]}
 */
var productExceptSelf = function(nums) {

    const pref = new Array(nums.length)
    pref[0] = 1
    for(let i = 1; i < nums.length; i++){
        pref[i] = pref[i-1] * nums[i-1]
    }
    const suf = new Array(nums.length)
    suf[nums.length-1] = 1
    for(let i = nums.length-2; i > -1; i--){
        suf[i] = suf[i+1] * nums[i+1]
    }
    const ans = []
  
    for( let index in pref){
        ans[index] = pref[index] * suf[index]
    }
  
    return ans;
  };

  const res = productExceptSelf([1,2,3,4])