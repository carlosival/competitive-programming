var maxProduct = function(array) {
    
  let minProd = 1;
  let maxProd = 1 ;
  let temp = 0;
  let MaxGlobal = null;

  for (let index of array) {
    if(index !== 0){
    temp = index * maxProd;
    maxProd = Math.max(index, index * maxProd, index * minProd);
    minProd = Math.min(index, temp, index * minProd);
    
    MaxGlobal = MaxGlobal !== null? Math.max(MaxGlobal,maxProd): maxProd
    
    }else{
     MaxGlobal = Math.max(index, MaxGlobal) 
     minProd = 1;
     maxProd = 1; 
    }
  
  }
  
  return MaxGlobal;

  };

let nums = [2,3,-2,4];
let nums1 = [-2,0,-1,-8]
let nums2 = [-4,-3,-2]
let res = maxProduct(nums2);
console.log(res)