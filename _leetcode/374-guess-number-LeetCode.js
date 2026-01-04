/** 
 * Forward declaration of guess API.
 * @param {number} num   your guess
 * @return 	     -1 if num is higher than the picked number
 *			      1 if num is lower than the picked number
 *               otherwise return 0
 * var guess = function(num) {}
 */

 var guess = function(num) {
    if(num - pick === 0){
        return 0
    }else if(num - pick > 0){
      return -1
    }else {
        return 1
    }
 }  

/**
 * @param {number} n
 * @return {number}
 */
var guessNumber = function(n) {
    
    return binarySearch(1,1,n)

};

function binarySearch(num,left,right){
    if(guess(num) === 0){
        return num
    }else if(guess(num) === 1){
        return binarySearch(Math.ceil((num+right)/2),num,right)
    }else{
        return binarySearch(Math.ceil((left+num)/2),left,num)
    }
}

const pick = 6
const num = 10



const res = guessNumber(num)