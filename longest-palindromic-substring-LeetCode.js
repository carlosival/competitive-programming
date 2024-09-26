/**
 * @param {string} s
 * @return {string}
 */

var validPalindrome = function(l,r,s){
    while(l < r && s[l] === s[r]){
      l++;
      r--
    }
     return l >= r;
   }
   
   var longestPalindrome = function(s) {
       let max = 0;
       let lr = 0;
       let rr = 0;
       for(let i=0;i < s.length; i++){
          if(s.length - i > max){
              let start = i
              let end = s.length-1
              let stop = false;
              while(start <= end && !stop){
              if(validPalindrome(start,end,s) && end - start > max){
                  stop = true;
                  max = end - start
                  lr = start;
                  rr = end;
              }
              end--;
              }
          }
       }
   
        return s.substring(lr, rr+1);
   };

  const s = "cbzd";

 const res = longestPalindrome(s);
 
 console.log(res)