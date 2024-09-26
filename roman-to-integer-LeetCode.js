
/**
 * @param {string} s
 * @return {number}
 */
 var romanToInt = function(s) {
    let hashMap = new Map();
    hashMap.set("I",1)
    hashMap.set("IV",4)
    hashMap.set("V",5)
    hashMap.set("IX",9)
    hashMap.set("X",10)
    hashMap.set("XL",40)
    hashMap.set("L",50)
    hashMap.set("XC",90)
    hashMap.set("C",100)
    hashMap.set("CD",400)
    hashMap.set("D",500)
    hashMap.set("CM",900)
    hashMap.set("M",1000)
    
 let result = 0
 for(let i= s.length-1; i>=0; i--){
   if(i!==0 && hashMap.has(s[i-1]+s[i])){
    result += hashMap.get(s[i-1]+s[i])
    i--;     
   }else{
    result += hashMap.get(s[i])
   }
 }

  return result;
};

const s = "LVIII"
const s1 = "MCMXCIV"
const re = romanToInt(s1)
console.log(re)
