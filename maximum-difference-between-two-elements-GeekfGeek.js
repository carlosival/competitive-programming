
/**
 * 
 * Given an array arr[] of integers, 
 * find out the maximum difference between any 
 * two elements such that larger element appears after the smaller number. 
 * 
 */


function maxDiff(array){
  
    if(array.length < 2){
        return 0;
    }

  let max_diff = array[1] - array[0];
  let local_min_ele_index = minIndex(array,0,1);
  let local_max_ele_index = maxIndex(array,0,1);
  let current_diff = max_diff;
  let global_min = local_min_ele_index;

  for(let i = 2; i < array.length; i++){
    current_diff = array[i] - array[global_min];
    
    
    if(current_diff > max_diff){
        max_diff = current_diff;
        local_max_ele_index = maxIndex(array,i,global_min);
        local_min_ele_index = minIndex(array,i,global_min)
    } 
     if(array[i] < array[global_min] ){
          global_min = i;  
     }
    
        
  }
 return (max_diff < 1)? 0: [array[local_min_ele_index],array[local_max_ele_index]] 
}

function maxIndex(array,indexa,indexb) {
    return array[indexa] >= array[indexb]? indexa : indexb
}

function minIndex(array,indexa,indexb){
    return array[indexa] <= array[indexb]? indexa : indexb
}

 const array = [2, 3, 10, 6, 4, 8, 1];
 const array1 = [2, 1, 2, 1, 0, 1, 2];
 const result = maxDiff(array1)

 console.log(result);