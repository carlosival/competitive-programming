/**
 * @param {string} s
 * @return {number}
 */
 var lengthOfLongestSubstring = function(s) {
    let longest = 0;
    let substring = new Map();
    let cant_sub = 0;
    for(let i=0; i< s.length; i++){

      if(!substring.has(s[i])){
        substring.set(s[i],i)
        cant_sub++;
      }else{
        i = substring.get(s[i])
        substring = new Map();
        cant_sub = 0;       
      }  
        
      if(cant_sub > longest){
       longest = cant_sub;
      }


    }
    return longest;
};


const s = "abcabcbb"
const s1 = "bbbbb"
const s2 = "pwwkew"
const s3 = "dvdf"
const result = lengthOfLongestSubstring(s3)
console.log(result);

