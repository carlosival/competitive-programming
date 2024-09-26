/*
 Explicacion
 https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/solutions/2783796/C-Carry-forward-or-Dictionary-or-Sliding-Window-or-Detailed-Explanation-Set-vs-Map/
*/

function slidingWindowMaxSum(arr, k) {
    
    if(arr.length < k){
        return 0;
    }  
    
    let maxSum = 0;
    let windowSum = 0;
    let map = new Map();
    
    // Generate the first window
    for(let i = 0; i < k; i++){
        if(!map.has(arr[i])){
            map.set(arr[i],1)
        }else{
            map.set(arr[i],(map.get(arr[i])+1))
        }
        windowSum+=arr[i];

        if(map.size === k){
            maxSum = Math.max(maxSum,windowSum);
        }
    }

    for(let j = k; j < arr.length; j++){
        
        windowSum += arr[j] - arr[j-k]
        
        // delete the element or decrement
        if(map.get(arr[j-k]) === 1){
            map.delete(arr[j-k]);
        }else{
            map.set(arr[j-k], (map.get(arr[j-k])-1))
        }
        
        // add a new element or increment
        if(!map.has(arr[j])){
            map.set(arr[j],1)
        }else{
            map.set(arr[j], (map.get(arr[j])+1))
        }
        
        if(map.size === k){
            maxSum = Math.max(maxSum,windowSum);
        }
    } 
    return maxSum;
}

let nums = [1,5,4,2,9,9,9]; let k = 3

let res = slidingWindowMaxSum(nums,k)

console.log(res);