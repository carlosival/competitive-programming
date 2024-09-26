/**
 * @param {number[]} nums
 * @return {boolean}
 */

function swap(i,j,arr){
    if(i < 0 || j < 0) return;
    const temp = arr[i];
    arr[i] = arr[j];
    arr[j] = temp
}

var canBeIncreasing = function(nums) {
  
    let count = 0;
    for(let i = 1; i < nums.length; i++){
        if( nums[i-1] >= nums[i] ){
            count++;
            if(count > 1){
                return false;
            }
            if(i > 1 && nums[i-2] >= nums[i]){
              // Esto depende
              if((i < nums.length -1) && nums[i+1] > nums[i-1])  
                  nums[i] = nums[i - 1];
            }
            
        }
        
    }

    return  count > 1;
};


const res = canBeIncreasing([105,924,32,968])
console.log(res)