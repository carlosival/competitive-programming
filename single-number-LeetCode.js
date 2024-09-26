/**
 * USING BITWISE XOR OPERATOR (USING CONSTANT SPACE) 
 */

function singlenumberXOR(nums){
  let result = 0
  nums.forEach(elem =>{
     result = result ^ elem
  })
  return result;
}


/**
 * @param {number[]} nums
 * @return {number}
 */
 var singleNumber = function(nums) {
    const number = new Map();
    nums.forEach(elem => {
      if(number.has(elem)){ 
        number.delete(elem)
      }else{
      number.set(elem,1)
      }
    });
    const iterator1 = number.keys();
    return iterator1.next().value;
};
const array = [4,1,2,1,2]
const array1 = [2,2,1]
const result = singlenumberXOR(array);
console.log(result);