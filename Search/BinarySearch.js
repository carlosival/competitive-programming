


function binarySearch(elem, start, end, sortedArr){
    if(start > end){ // otra condicion de parada o base case;
            return -1; //Return where suppose to be the element if it not found You can also return -1 if not found

    }
    
    const mid = Math.floor((start+end)/2)
    
    if(elem === sortedArr[mid]){ // Found the element base case stop
      return mid; // Return the position
    }
    
    if(elem < sortedArr[mid]){
       end = mid-1
    }else if(elem > sortedArr[mid]){
        start = mid+1
    }

   return binarySearch(elem,start,end,sortedArr);
}

function binarySearchIterative(elem, start, end, sortedArr){
  let mid = null
while(start < end){
    mid = Math.floor((start+end)/2)
  
    if(elem === sortedArr[mid]){ // Found the element base case stop
      return mid; // Return the position
    }
    
    if(elem < sortedArr[mid]){
       end = mid-1
    }else if(elem > sortedArr[mid]){
        start = mid+1
    }
  }
   return start //sortedArr[start] === elem ? start : -1
}

// where should be a element
function binarySearchWhereShouldBe(elem, start, end, sortedArr){
  let mid = null
while(start <= end){
    mid = Math.floor((start+end)/2)
  
    if(elem === sortedArr[mid]){ // Found the element base case stop
      return mid; // Return the position
    }
    
    if(elem < sortedArr[mid]){
       end = mid-1
    }else if(elem > sortedArr[mid]){
        start = mid+1
    }
  }
  return start 

}




const arraA = [1,3]

const index = binarySearchWhereShouldBe(2,0,arraA.length-1,arraA)

console.log(index)