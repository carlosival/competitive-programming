/**
 * @param {number[]} nums
 * @return {number}
 */
var longestConsecutive = function(nums) {
 
    let map = {};
    let longseq = 0; 
 
    for( const num of nums){
        map[num] = num
    }
    
    for(const num of nums){
            if(map[num-1] === undefined){
            let start = num
            let tempseq = 0;
            while(map[start] !== undefined){
                tempseq++;
                start++;
            }
            longseq = Math.max(longseq,tempseq)

        }
        }
         return longseq
}

function longestConsecutivePass(nums){
    if (nums == null || nums.length === 0) return 0;
  
  const set = new Set(nums);
  let max = 0;

  for (let num of set) {
    if (set.has(num - 1)) continue;  // make sure starting from the beginning of sequence

    let currNum = num;
    let currMax = 1;

    while (set.has(currNum + 1)) {
      currNum++;
      currMax++;
    }
    max = Math.max(max, currMax);
  }

  return max;
}



const nums = [100,4,200,1,3,2]
const nums1 = [0,3,7,2,5,8,4,6,0,1]
const nums3 = [9,1,-3,2,4,8,3,-1,6,-2,-4,7]
const res = longestConsecutivePass(nums)

console.log(res)
            



