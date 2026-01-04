/**
 * @param {number[]} height
 * @return {number}
 */
function maxArea(height) {
     let lPointer = 0;
     let rPointer = height.length - 1
     let diff = rPointer - lPointer
     let maxArea = Math.min(height[lPointer],height[rPointer]) *  diff
     let currArea = maxArea;  
    while(lPointer < rPointer){
        diff = rPointer - lPointer
        currArea = Math.min(height[lPointer],height[rPointer]) *  diff

        if(currArea > maxArea){
            maxArea = currArea
        }


        if(height[lPointer] > height[rPointer]){
               rPointer--;
        }else{
            lPointer++;
        }
    }
    return maxArea;
};

const height = [1,8,6,2,5,4,8,3,7];

const result = maxArea(height);

console.log(result)