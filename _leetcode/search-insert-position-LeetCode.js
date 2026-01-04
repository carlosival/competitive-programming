/*
  Binary search
*/
function binarySearch(elem, start, end, sortedArr){
    if(start > end){ // otra condicion de parada o base case;
            return end+1; //Return where suppose to be the element if it not found You can also return -1 if not found

    }
    const mid = Math.floor((start+end)/2)
    
    if(elem === sortedArr[mid]){ // Found the element base case stop
      return mid; // Return the position
    }else if(elem < sortedArr[mid]){
       return  binarySearch(elem,start,mid-1,sortedArr)
    }else if(elem > sortedArr[mid]){
        return  binarySearch(elem,mid+1,end,sortedArr)
    }
  
}

/**
 * @param {number[]} nums
 * @param {number} target
 * @return {number}
 */
var searchInsert = function(nums, target) {
    const index = binarySearch(target,0,nums.length-1,nums)
    return index
};