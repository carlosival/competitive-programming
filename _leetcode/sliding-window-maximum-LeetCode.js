/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number[]}
 */
var maxSlidingWindow = function(nums, k) {
    
    /** La idea es tener un sliding window with a monotonic decresing queue */

    let queue = []
    let arr_res = []
    let window = [];
    // Generate the first window
    for(let i = 0; i < k; i++){
       window.push(nums[i]);
       while((queue.length !== 0) && (queue[queue.length -1] < nums[i])){
        queue.pop();
       }
        queue.push(nums[i])
    }
    
    arr_res.push(queue[0])
    // Slide the window through array
    for(let i = k; i < nums.length; i++){
        // remove the lefts element of the window
        leftes_windows = window.shift();
         
        // if the remove element is equal to top of MQ remove also from MQ
        if(leftes_windows === queue[0])
        {
            queue.shift();
        }

        // Insert the new element to windows
        window.push(nums[i]);
       // Add  ele to MQ      
       while((queue.length !== 0) && (queue[queue.length -1] < nums[i])){
        queue.pop();
       }
       queue.push(nums[i])

       // Add the top element of MQ to array_of max windows
       arr_res.push(queue[0])
    } 
    return arr_res;
};

let arr = [-7,-8,7,5,7,1,6,0]
let k = 4

let res = maxSlidingWindow(arr,k)

console.log(res)