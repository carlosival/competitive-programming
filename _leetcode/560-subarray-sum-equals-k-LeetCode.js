var subarraySum = function(nums, k) {
    let equalK = 0   
    let prefixSum = 0
    let prefixSumMap = new Map()
    prefixSumMap.set(prefixSum,1)
       
    for(let num of nums){  
       prefixSum += num
       if(prefixSumMap.has(prefixSum-k)) equalK += prefixSumMap.get(prefixSum-k)
    
       if(prefixSumMap.has(prefixSum)){
          prefixSumMap.set(prefixSum,(prefixSumMap.get(prefixSum)+1))
       }else{
         prefixSumMap.set(prefixSum,1)
       }   
    }

   return equalK
};

let nums = [1,1,1]; 
let k = 2;

let res = subarraySum(nums,k)

console.log(res)