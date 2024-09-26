/*
  Analizar BRC

*/


/**
 * @param {string[]} strs
 * @return {string}
 */
 var longestCommonPrefix = function(strs) {
    

    // find Lowest string
   let lowstring = strs.reduce((previousValue,currentValue,currentIndex,arr) => {
      return previousValue.length > currentValue.length? currentValue : previousValue
    })

    for(let i=lowstring.length; i > 0; i--){
       sub = lowstring.slice(0,i)    
       find = strs.every(elem => elem.startsWith(sub))
       if(find){
        return sub;
       }
    }

  return "";

};


strs = ["flower","flow","flight"]
strs1 = ["reflower","flow","flight"]


console.log(longestCommonPrefix(strs1))
