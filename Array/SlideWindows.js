var SlidingDinamicWindows= function(nums,k){

  let start, end, flip = 0;
  let long = 0;

   for(let i= 0; i < nums.length; i++){
      if(nums[i] === 1 || flip < k){
         if(nums[i] === 0) flip++
         end = i
      }else{
        while(nums[start] !== 0){
          start++;
        }
        flip--
        start++
      }
      long = end+1 - start;

   }
}

nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2


var slidingWindow = function(arr,k) {
    let lower = 0;
    let upper = k;
    let calc = 0;
    // fill the windows
    while(lower < upper && lower < arr.length){
      calc+= arr[lower]
      lower++;
    }

  // Analize firts window
    if(lower <= arr.length) return calc
  
  // slid the windows
  for(let i= lower; i < arr.length;i++){
    // remove firts
    let firts = i - k
    calc-=arr[firts]
    // add new
    calc+= arr[i]
  }
};




function slidingWindowMaxSum(arr, k) {
    let maxSum = 0;
    // Generate the first window
    for(let i = 0; i < k; i++){
        maxSum+=arr[i];
    }
    let windowSum = maxSum
    // Slide the window through array
    for(let i = k; i < arr.length; i++){
        windowSum += arr[i] - arr[i-k]

        maxSum = Math.max(windowSum,maxSum)
    } 
    return maxSum;
}

let arr = [1,2,7,1,5]
let k = 2

let res = slidingWindowMaxSum(arr,k)

console.log(res)