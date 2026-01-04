/**
 * @param {string} s
 * @return {boolean}
 */
var isPalindrome1 = function(s) {
    if(s === "") return true
    const pattern = /[^a-zA-Z0-9]/g;
    const resultString = s.toLowerCase().replace(pattern, '')
 
     let i = 0;
     let j = resultString.length-1;
      while(i < j){
        if(resultString[i] !== resultString[j]){
            return false
        }

        i++
        j--
      }
      return true
 };


var cleanString = function(s) {
  const pattern = /[^a-zA-Z0-9]/g;
  const resultString = s.toLowerCase().replace(pattern, '');
  return resultString;
 };

 var checkPalindrome =function(l,r, str) {
  if(l>r){
      return true;
  }

  if(str[l] !== str[r]){
      return false
  }

  return checkPalindrome(++l,--r,str)
};

var isPalindrome = function(s){
  const cleanStr = cleanString(s)
 return checkPalindrome(0,cleanStr.length-1,cleanStr)
};

const s = "A man, a plan, a canal: Panama"
const s1 = "race a car"
const res = isPalindrome(s)

console.log(res)