/**
 * @param {number[]} numbers
 * @param {number} target
 * @return {number[]}
 */
var twoSum = function(numbers, target) {
    
  let right = 0;
  let left = numbers.length-1

  while(right < left){
     let sum = numbers[right] + numbers[left]
        if( sum === target){
            return [right+1, left+1]
        }
        if( sum > target){
            left--;
        }
        if(sum < target){
            right++;
        }
  }

};

//const numbers = [2,7,11,15]; const target = 9
//const numbers = [2,3,4]; const target = 6
const numbers = [-1,0]; const target = -1

const res = twoSum(numbers,target)
console.log(res)