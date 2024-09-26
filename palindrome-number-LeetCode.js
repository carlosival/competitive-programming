// Find the first digit
function firstDigit(n)
{
     
    // Find total number of digits 
    let digits = Math.floor(Math.log(n)/Math.log(10)) + 1
 
    // Find first digit
    n = Math.floor(n / Math.pow(10, 3))
 
  

    // Return first digit 
    return n;
}
 
// Find the last digit
function lastDigit(n){
     
    // return the last digit
    return (n % 10)
}


/**
 * @param {number} x
 * @return {boolean}
 */
 var isPalindrome = function(x) {
  if(x<0){ // handle negative number
    return false;
  }
  // Find total number of digits 
  let digits = Math.floor(Math.log(x)/Math.log(10)) + 1
  let half = Math.floor(digits/2)

  // Start Left from power 10 digits - 1 get last
  let dig = 0;
  let i = digits - 1
  let j = 1
  let left = 0;
  let rigth = 0;
  let parada = false;
  while(dig < half && !parada){

    left = Math.floor(x/Math.pow(10,i))%10
    rigth = Math.floor((x % Math.pow(10,j)) / Math.pow(10,j-1))
    
    if(left !== rigth){
      parada = true;
    }
    dig++
    i--
    j++
  }

  return !parada;
};

let isPalind= isPalindrome(45754)
console.log(isPalind)