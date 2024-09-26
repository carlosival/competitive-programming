/**
 * @param {number[]} nums
 * @param {number} target
 * @return {number[]}
 */

 /*
   View the solution article using hash table.
   Success Details 
   Runtime: 124 ms, faster than 55.86% of JavaScript online submissions for Two Sum.
   Memory Usage: 45.1 MB, less than 7.16% of JavaScript online submissions for Two Sum.
 */

  var twoSumHash = function(nums, target){
    const hashMap = new Map();
    nums.forEach((value,index)=>{
      hashMap.set(value,index)
    })

    for(let i = 0; i < nums.length; i++){
        let complemento = target - nums[i]
        if(hashMap.has(complemento) && hashMap.get(complemento) != i ){
          return [i,hashMap.get(complemento)]
        }
    }
     return [];
  } 
  
  /*
    Bruteforce aproach
  */
   
  var twoSum = function(nums, target) {
      let i = 0;
      let j = 0;
      let stop = false;
      arr = []
      while(i < nums.length-1 && !stop){
          j= i;
          while(j < nums.length  && !stop){
                if(nums[i] + nums[j] == target && i !== j ){
                    stop = true;
                    arr.push(i);
                    arr.push(j);
                }
              j++;
          }
          i++;
      }
    return arr;
  };

 let listA = [3,2,4]
 let m = 6
 let two = twoSumHash(listA, m)

 console.log(two)