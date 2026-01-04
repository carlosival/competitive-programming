
function isIncreasing(inflex,pos,arr){
    return inflex === -1 && arr[pos] > arr[pos-1] && arr[pos] < arr[pos+1]
}

function isDecreasing(inflex,pos,arr){
    return (inflex !== -1 && arr[pos] < arr[pos-1] && arr[pos] > arr[pos+1]); 
}
function isInflexion(inflex,pos,arr){
    return inflex === -1 && arr[pos] > arr[pos-1] && arr[pos] > arr[pos+1]
    
}


/**
 * @param {number[]} arr
 * @return {boolean}
 */
var validMountainArray = function(arr) {
   if(arr.length < 3) return false;
   let inflexionPoint = -1

    for(let i = 1; i < arr.length-1;i++){
         if( isInflexion(inflexionPoint,i,arr) || isIncreasing(inflexionPoint,i,arr) || isDecreasing(inflexionPoint,i,arr)){
            if(isInflexion(inflexionPoint,i,arr)){inflexionPoint = i}
         }   else {
             return false;
         }
    }
    return inflexionPoint !== 1
};

const arr = [0,3,2,1]
const res = validMountainArray(arr)
